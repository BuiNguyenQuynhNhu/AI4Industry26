#!/usr/bin/env python3
"""Benchmark & Ablation runner reporting Exact Match, per-category accuracy, Recall@K, ECE, and latency."""

from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.calibration import compute_ece
from src.config import load_config
from src.pipeline import build_pipeline_from_config
from src.schemas import QuestionInput


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Evaluate Unified RAG + Laya 0.5 on JSONL benchmark.")
    parser.add_argument("--dataset", type=Path, default=Path("eval/sample_questions.jsonl"))
    parser.add_argument("--profile", default=None)
    parser.add_argument("--mode", choices=["accuracy", "fast"], default=None)
    parser.add_argument("--disable-visual", action="store_true", help="Ablation: disable scanned page image escalation")
    parser.add_argument("--disable-crag", action="store_true", help="Ablation: disable CRAG retry")
    parser.add_argument("--disable-reranker", action="store_true", help="Ablation: disable cross-encoder reranker")
    parser.add_argument("--mock", action="store_true")
    parser.add_argument("--no-dense", action="store_true")
    parser.add_argument("--out-json", type=Path, default=Path("eval/outputs/eval_summary.json"))
    args = parser.parse_args(argv)

    cfg = load_config(args.profile)
    if args.disable_visual:
        cfg.pipeline.enable_visual_escalation = False
    if args.disable_crag:
        cfg.pipeline.enable_crag_retry = False
    if args.disable_reranker:
        cfg.retrieval.use_reranker = False

    pipeline = build_pipeline_from_config(cfg, mock=args.mock, load_dense_models=not args.no_dense)
    rows = [json.loads(line) for line in args.dataset.read_text(encoding="utf-8").splitlines() if line.strip()]

    correct_flags: list[int] = []
    confidences: list[float] = []
    latencies: list[float] = []
    recall_hits: list[int] = []
    path_counts: dict[str, int] = defaultdict(int)
    cat_hits: dict[str, list[int]] = defaultdict(list)
    fmt_hits: dict[str, list[int]] = defaultdict(list)
    details: list[dict] = []

    for idx, row in enumerate(rows, start=1):
        qid = str(row.get("id", f"q{idx:03d}"))
        gold = {str(x).upper() for x in row["answers"]}
        gold_pages = {int(p) for p in row.get("gold_pages", [])}
        q = QuestionInput(
            question_id=qid,
            question=str(row["question"]),
            options={str(k).upper(): str(v) for k, v in row["options"].items()},
            format_hint=row.get("format"),
            image_paths=list(row.get("image_paths", [])),
        )
        res = pipeline.answer(q, mode=args.mode)
        pred = {x.upper() for x in res.answers}
        is_exact = int(pred == gold)
        correct_flags.append(is_exact)
        confidences.append(float(res.confidence))
        latencies.append(float(res.elapsed_seconds))
        path_counts[res.path_taken] += 1

        category = str(row.get("category", res.q_type))
        cat_hits[category].append(is_exact)
        fmt_hits[str(row.get("format", res.q_format))].append(is_exact)

        ret_pages = {c.page for c in res.retrieved}
        if gold_pages:
            recall_hits.append(int(bool(ret_pages & gold_pages)))

        details.append(
            {
                "id": qid,
                "gold": sorted(gold),
                "pred": sorted(pred),
                "exact_match": bool(is_exact),
                "confidence": res.confidence,
                "path_taken": res.path_taken,
                "elapsed_seconds": res.elapsed_seconds,
                "retrieved_pages": sorted(ret_pages),
                "used_images": res.used_images,
                "crag_retried": res.crag_retried,
                "critique_triggered": res.critique_triggered,
            }
        )

    n = len(correct_flags)
    summary = {
        "dataset": str(args.dataset),
        "profile": cfg.profile_name,
        "mode": args.mode or cfg.pipeline.mode,
        "ablations": {
            "visual_escalation": cfg.pipeline.enable_visual_escalation,
            "crag_retry": cfg.pipeline.enable_crag_retry,
            "reranker": cfg.retrieval.use_reranker,
        },
        "count": n,
        "exact_match_accuracy": round(sum(correct_flags) / n, 4) if n else 0.0,
        "ece": round(compute_ece(confidences, correct_flags), 4) if n else 0.0,
        "retrieval_page_hit_rate": round(sum(recall_hits) / len(recall_hits), 4) if recall_hits else None,
        "sla_under_90s_rate": round(sum(1 for t in latencies if t <= 90.0) / n, 4) if n else 0.0,
        "latency_p50_s": round(float(np.percentile(latencies, 50)), 3) if latencies else 0.0,
        "latency_p95_s": round(float(np.percentile(latencies, 95)), 3) if latencies else 0.0,
        "latency_max_s": round(max(latencies), 3) if latencies else 0.0,
        "by_category": {k: round(sum(v) / len(v), 4) for k, v in sorted(cat_hits.items())},
        "by_format": {k: round(sum(v) / len(v), 4) for k, v in sorted(fmt_hits.items())},
        "path_counts": dict(path_counts),
        "details": details,
    }

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    printable = {k: v for k, v in summary.items() if k != "details"}
    print(json.dumps(printable, indent=2, ensure_ascii=False))
    print(f"Saved detailed eval report to {args.out_json}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
