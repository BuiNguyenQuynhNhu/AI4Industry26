#!/usr/bin/env python3
"""Competition inference CLI for Unified Multimodal RAG + Laya 0.5 (vega-U)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from src.config import load_config
from src.pipeline import build_pipeline_from_config
from src.schemas import QuestionInput
from src.text_utils import parse_mcq_text


def _load_jsonl_questions(path: Path) -> list[QuestionInput]:
    questions: list[QuestionInput] = []
    for idx, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        stripped = line.strip()
        if not stripped:
            continue
        item = json.loads(stripped)
        questions.append(
            QuestionInput(
                question_id=str(item.get("id", f"q{idx:03d}")),
                question=str(item["question"]),
                options={str(k).upper(): str(v) for k, v in item.get("options", {}).items()},
                format_hint=item.get("format"),
                image_paths=list(item.get("image_paths", [])),
            )
        )
    return questions


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="AI4Industry 2026 — Unified RAG + Laya 0.5 CLI")
    parser.add_argument("--profile", default=None, help="Config profile (dev_local | comp_16gb | comp_24gb | path.yaml)")
    parser.add_argument("--mode", choices=["accuracy", "fast"], default=None, help="Override pipeline mode")
    parser.add_argument("--question", default=None, help="Raw single MCQ text (e.g. 'Câu hỏi... a) ... b) ...')")
    parser.add_argument("--format", dest="format_hint", choices=["SINGLE", "MULTI", "TRUE_FALSE"], default=None)
    parser.add_argument("--input-jsonl", type=Path, default=None, help="Batch JSONL input file")
    parser.add_argument("--output-jsonl", type=Path, default=None, help="Where to write JSONL predictions")
    parser.add_argument("--mock", action="store_true", help="Run zero-weight deterministic mock engine (no GPU needed)")
    parser.add_argument("--no-dense", action="store_true", help="Skip loading BGE-M3 / Reranker (BM25-only test)")
    parser.add_argument("--show-trace", action="store_true", help="Print full trace JSON")
    args = parser.parse_args(argv)

    cfg = load_config(args.profile)
    pipeline = build_pipeline_from_config(cfg, mock=args.mock, load_dense_models=not args.no_dense)

    if args.question:
        q = parse_mcq_text(args.question, question_id="cli_1", format_hint=args.format_hint)
        res = pipeline.answer(q, mode=args.mode)
        if args.show_trace:
            print(json.dumps(res.to_dict(), indent=2, ensure_ascii=False))
        else:
            print(f"Đáp án   : {res.answer_text} ({res.q_format} | {res.q_type})")
            print(f"Tin cậy  : {res.confidence:.1%} | Nhánh: {res.path_taken} | Thời gian: {res.elapsed_seconds:.2f}s")
            print(f"Trang    : {res.cited_pages}")
            if res.used_images:
                print(f"Ảnh scan : {res.used_images}")
            print(f"Giải thích:\n{res.explanation}")
        return 0

    if args.input_jsonl:
        questions = _load_jsonl_questions(args.input_jsonl)
        records = []
        for q in questions:
            res = pipeline.answer(q, mode=args.mode)
            row = {
                "id": res.question_id,
                "answers": res.answers,
                "answer_text": res.answer_text,
                "confidence": res.confidence,
                "path_taken": res.path_taken,
                "q_type": res.q_type,
                "q_format": res.q_format,
                "cited_pages": res.cited_pages,
                "elapsed_seconds": res.elapsed_seconds,
                "used_images": res.used_images,
                "explanation": res.explanation,
            }
            if args.show_trace:
                row["trace"] = res.to_dict()
            records.append(row)
            print(f"[{res.question_id}] -> {res.answer_text} ({res.confidence:.1%}, {res.path_taken}, {res.elapsed_seconds:.2f}s)")
        if args.output_jsonl:
            args.output_jsonl.parent.mkdir(parents=True, exist_ok=True)
            args.output_jsonl.write_text(
                "\n".join(json.dumps(r, ensure_ascii=False) for r in records) + "\n",
                encoding="utf-8",
            )
            print(f"Saved {len(records)} predictions to {args.output_jsonl}")
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
