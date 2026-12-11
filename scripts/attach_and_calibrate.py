#!/usr/bin/env python3
"""Self-supervised domain alignment (`vegaml.attach`) + Temperature & Split Conformal calibration."""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.calibration import (
    CalibrationParams,
    compute_ece,
    fit_conformal_quantile,
    fit_temperature_choice,
    scale_choice_probs,
)
from src.chunking import load_markdown_corpus
from src.config import load_config
from src.engine.unified_qwen_vega import UnifiedQwenVegaEngine
from src.retrieval import HybridKnowledgeIndex
from src.schemas import QuestionInput


def run_attach(reader_model_id: str, corpus_dir: Path, output_dir: Path, max_texts: int) -> None:
    import vegaml

    _, children = load_markdown_corpus(corpus_dir)
    texts = [c.text.strip() for c in children if len(c.text.strip()) >= 40][:max_texts]
    if len(texts) < 100:
        raise ValueError(
            f"Found only {len(texts)} corpus chunks in {corpus_dir}; vegaml.attach recommends >=100 (ideally 1,000+)."
        )
    output_dir.mkdir(parents=True, exist_ok=True)
    print(f"Running vegaml.attach(backbone={reader_model_id!r}, texts={len(texts)}, out_dir={str(output_dir)!r})...")
    vegaml.attach(backbone=reader_model_id, texts=texts, out_dir=str(output_dir))
    print(f"Saved domain-aligned port artifacts to {output_dir}.")


def run_calibrate(profile: str | None, val_jsonl: Path, output_path: Path, alpha: float) -> None:
    cfg = load_config(profile)
    index = HybridKnowledgeIndex(cfg.paths.index_dir)
    engine = UnifiedQwenVegaEngine(cfg.engine, calibration=CalibrationParams())

    rows = [json.loads(line) for line in val_jsonl.read_text(encoding="utf-8").splitlines() if line.strip()]
    logits_list: list[list[float]] = []
    label_indices: list[int] = []
    raw_probs_list: list[dict[str, float]] = []
    true_keys: list[str] = []
    confs_before: list[float] = []
    correct_flags: list[int] = []

    for row in rows:
        opts = {str(k).upper(): str(v) for k, v in row["options"].items()}
        gold = [str(x).upper() for x in row["answers"]]
        if len(gold) != 1 or gold[0] not in opts:
            continue
        keys = list(opts.keys())
        q = QuestionInput(
            question_id=str(row.get("id", "")),
            question=str(row["question"]),
            options=opts,
            format_hint="SINGLE",
        )
        route = engine.route_question(q)
        ev = index.search(f"{q.question} " + " ".join(opts.values()), max_parents=cfg.retrieval.max_parents)
        s1 = engine.score_options(q, route, ev)

        probs = [max(s1.option_probs.get(k, 1e-9), 1e-9) for k in keys]
        logits_list.append([math.log(p) for p in probs])
        label_indices.append(keys.index(gold[0]))
        raw_probs_list.append(dict(zip(keys, probs)))
        true_keys.append(gold[0])

        pred = keys[max(range(len(keys)), key=lambda i: probs[i])]
        confs_before.append(max(probs))
        correct_flags.append(int(pred == gold[0]))

    if not logits_list:
        raise ValueError(f"No single-choice validation rows found in {val_jsonl}.")

    ece_before = compute_ece(confs_before, correct_flags)
    best_temp = fit_temperature_choice(logits_list, label_indices)

    scaled_probs_list = [scale_choice_probs(p, best_temp) for p in raw_probs_list]
    confs_after = [max(p.values()) for p in scaled_probs_list]
    ece_after = compute_ece(confs_after, correct_flags)
    q_hat = fit_conformal_quantile(scaled_probs_list, true_keys, alpha=alpha)

    params = CalibrationParams(
        choice_temperature=round(best_temp, 4),
        binary_temperature=round(best_temp, 4),
        conformal_q_hat=round(q_hat, 4),
        conformal_alpha=alpha,
        val_ece_before=round(ece_before, 4),
        val_ece_after=round(ece_after, 4),
    )
    params.save(output_path)
    print(
        f"Calibration complete on {len(logits_list)} val rows:\n"
        f"  choice_temperature = {params.choice_temperature}\n"
        f"  conformal_q_hat    = {params.conformal_q_hat} (alpha={alpha})\n"
        f"  ECE before -> after: {params.val_ece_before:.4f} -> {params.val_ece_after:.4f}\n"
        f"Saved to {output_path}"
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Align Qwen3.5-4B with vegaml.attach() and calibrate probabilities.")
    parser.add_argument("--profile", default="comp_16gb")
    parser.add_argument("--skip-attach", action="store_true")
    parser.add_argument("--max-texts", type=int, default=2000)
    parser.add_argument("--port-out", type=Path, default=None)
    parser.add_argument("--val-jsonl", type=Path, default=None, help="Calibration validation JSONL (~150 single-choice)")
    parser.add_argument("--alpha", type=float, default=0.05, help="Conformal miscoverage rate (0.05 => 95% coverage)")
    args = parser.parse_args(argv)

    cfg = load_config(args.profile)
    port_dir = args.port_out or Path(cfg.engine.vega_preset_or_port)

    if not args.skip_attach:
        run_attach(cfg.engine.reader_model_id, cfg.paths.corpus_dir, port_dir, args.max_texts)
    if args.val_jsonl:
        run_calibrate(args.profile, args.val_jsonl, port_dir / "calibration.json", args.alpha)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
