#!/usr/bin/env python3
"""Verify AI4Industry 2026 compliance: unique parameter count <= 7B, licenses, and strict offline mode."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.config import load_config
from src.engine.base import count_unique_torch_params
from src.pipeline import build_pipeline_from_config

LICENSE_MANIFEST = {
    "Qwen/Qwen3.5-4B": "Apache-2.0",
    "Qwen/Qwen3.5-0.8B": "Apache-2.0",
    "vegaml / vega-U (Laya 0.5 core)": "Apache-2.0",
    "BAAI/bge-m3": "MIT",
    "BAAI/bge-reranker-v2-m3": "Apache-2.0",
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify <= 7B unique parameter budget & offline execution.")
    parser.add_argument("--profile", default="comp_16gb")
    parser.add_argument("--limit", type=int, default=7_000_000_000)
    parser.add_argument("--out-json", type=Path, default=Path("eval/outputs/compliance_report.json"))
    parser.add_argument("--static-only", action="store_true", help="Print nominal budget without loading GPU weights")
    args = parser.parse_args(argv)

    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    cfg = load_config(args.profile)

    if args.static_only:
        nominal = {
            "qwen_shared_reader (Qwen3.5-4B incl. ViT)": 4_700_000_000 if "4B" in cfg.engine.reader_model_id else 800_000_000,
            "vega_u_engine_and_port": 80_000_000,
            "bge_m3_embedder": 568_000_000,
            "bge_reranker_v2_m3": 568_000_000 if cfg.retrieval.use_reranker else 0,
        }
        total = sum(nominal.values())
        report = {
            "mode": "static_estimate",
            "profile": cfg.profile_name,
            "variant": cfg.variant,
            "offline_env": {
                "HF_HUB_OFFLINE": os.environ.get("HF_HUB_OFFLINE"),
                "TRANSFORMERS_OFFLINE": os.environ.get("TRANSFORMERS_OFFLINE"),
            },
            "components": nominal,
            "unique_total_params": total,
            "limit": args.limit,
            "compliant": total <= args.limit,
            "margin_params": args.limit - total,
            "licenses": LICENSE_MANIFEST,
        }
    else:
        pipeline = build_pipeline_from_config(cfg, mock=False, load_dense_models=True)
        modules: dict = {}
        if hasattr(pipeline.decision_engine, "torch_modules"):
            modules.update(pipeline.decision_engine.torch_modules())  # type: ignore[attr-defined]
        if pipeline.embedder is not None and hasattr(pipeline.embedder, "torch_module"):
            modules["embedder_bge_m3"] = pipeline.embedder.torch_module()  # type: ignore[attr-defined]
        if pipeline.reranker is not None and hasattr(pipeline.reranker, "torch_module"):
            modules["reranker_bge_v2_m3"] = pipeline.reranker.torch_module()  # type: ignore[attr-defined]

        total, per_total, per_unique = count_unique_torch_params(modules)
        report = {
            "mode": "runtime_exact",
            "profile": cfg.profile_name,
            "variant": cfg.variant,
            "weight_shared": getattr(pipeline.decision_engine, "is_weight_shared", False),
            "per_component_raw": per_total,
            "per_component_unique": per_unique,
            "unique_total_params": total,
            "unique_total_billions": round(total / 1e9, 4),
            "limit": args.limit,
            "compliant": total <= args.limit,
            "margin_params": args.limit - total,
            "licenses": LICENSE_MANIFEST,
        }

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))
    status = "PASS (<= 7B)" if report["compliant"] else "FAIL (> 7B)"
    print(f"\n==> COMPLIANCE CHECK: {status} | total={report['unique_total_params']:,} / {args.limit:,}")
    return 0 if report["compliant"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
