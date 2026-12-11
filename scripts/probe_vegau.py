#!/usr/bin/env python3
"""Day-2 Go/No-Go Probe for Laya 0.5 (vegaml / vega-U) + Shared Qwen/Qwen3.5-4B Multimodal."""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.engine.base import count_unique_torch_params, suspend_forward_hooks
from src.engine.unified_qwen_vega import _find_processor_or_tokenizer, _find_torch_generative_model


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Go/No-Go probe for Laya 0.5 (vega-U) + Qwen3.5-4B weight sharing.")
    parser.add_argument("--preset", default="4b", help="vegaml preset ('4b' | '0.8b') or local port directory")
    parser.add_argument("--sample-image", type=Path, default=None, help="Optional page_XXX.png to test multimodal path")
    parser.add_argument("--out-json", type=Path, default=Path("eval/outputs/probe_vegau_report.json"))
    args = parser.parse_args(argv)

    report: dict = {
        "python": sys.version,
        "preset": args.preset,
        "checks": {},
        "verdict": "PENDING",
    }

    # 1. Environment & package check.
    try:
        import torch
        import transformers
        import vegaml

        report["checks"]["packages"] = {
            "ok": True,
            "torch": torch.__version__,
            "cuda_available": torch.cuda.is_available(),
            "gpu_name": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU",
            "gpu_vram_gb": (
                round(torch.cuda.get_device_properties(0).total_memory / (1024**3), 2)
                if torch.cuda.is_available()
                else 0.0
            ),
            "transformers": transformers.__version__,
            "vegaml": getattr(vegaml, "__version__", "unknown"),
        }
    except Exception as exc:
        report["checks"]["packages"] = {"ok": False, "error": str(exc)}
        report["verdict"] = "FAIL (missing vegaml/torch deps)"
        _save_and_print(report, args.out_json)
        return 1

    # 2. Load vegaml & inspect single-instance weight sharing.
    t0 = time.perf_counter()
    try:
        vega = vegaml.load(args.preset)
        shared_model = _find_torch_generative_model(vega)
        processor = _find_processor_or_tokenizer(vega)
        top_attrs = [a for a in dir(vega) if not a.startswith("__")]
        methods = [m for m in ("decide", "decide_image", "decide_image_text", "predict") if hasattr(vega, m)]

        unique_total = 0
        if shared_model is not None:
            unique_total, _, _ = count_unique_torch_params({"shared_reader": shared_model})

        report["checks"]["load_and_share"] = {
            "ok": shared_model is not None,
            "load_seconds": round(time.perf_counter() - t0, 2),
            "shared_model_type": type(shared_model).__name__ if shared_model is not None else None,
            "shared_reader_params": unique_total,
            "processor_found": type(processor).__name__ if processor is not None else None,
            "vega_methods": methods,
            "vega_attrs_sample": top_attrs[:30],
        }
    except Exception as exc:
        report["checks"]["load_and_share"] = {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        report["verdict"] = "FAIL (vegaml.load failed)"
        _save_and_print(report, args.out_json)
        return 1

    # 3. Vietnamese text decision test (Slide 5 example).
    try:
        t1 = time.perf_counter()
        state = (
            "Chuẩn 10BASE-T (IEEE 802.3i) dùng cáp xoắn cặp UTP và cấu trúc mạng hình sao (star). "
            "Chuẩn 10BASE2 dùng cáp đồng trục mảnh cấu trúc đường thẳng (bus). "
            "Chuẩn 10BASE5 dùng cáp đồng trục dày cấu trúc bus."
        )
        questions = {
            "answer": {
                "type": "choice",
                "instructions": "Chuẩn mạng nào sau đây sử dụng cấu trúc mạng hình sao và cáp xoắn cặp?",
                "criteria": {
                    "A": "10BASE-T",
                    "B": "10BASE2",
                    "C": "10BASE5",
                    "D": "Token Ring",
                },
            }
        }
        out = vega.decide(state, questions)
        ms = (time.perf_counter() - t1) * 1000.0
        ans_entry = out.get("answers", out).get("answer", {})
        choice = str(ans_entry.get("choice", "")).upper()
        report["checks"]["vietnamese_text_decide"] = {
            "ok": choice == "A",
            "latency_ms": round(ms, 1),
            "choice": choice,
            "raw": _json_safe(ans_entry),
        }
    except Exception as exc:
        report["checks"]["vietnamese_text_decide"] = {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    # 4. Multimodal scanned page image test (if sample image provided).
    if args.sample_image and args.sample_image.is_file():
        try:
            from PIL import Image

            t2 = time.perf_counter()
            img = Image.open(args.sample_image).convert("RGB")
            img.thumbnail((1024, 1024))
            if hasattr(vega, "decide_image"):
                img_out = vega.decide_image(
                    img,
                    {
                        "has_table_or_diagram": {
                            "type": "choice",
                            "instructions": "Trang sách này chủ yếu là văn bản hay có bảng biểu / hình vẽ?",
                            "criteria": {
                                "text_only": "chủ yếu văn bản chữ",
                                "visual": "có bảng biểu, sơ đồ hoặc hình vẽ kỹ thuật",
                            },
                        }
                    },
                )
                report["checks"]["multimodal_decide_image"] = {
                    "ok": True,
                    "latency_ms": round((time.perf_counter() - t2) * 1000.0, 1),
                    "raw": _json_safe(img_out),
                }
            else:
                report["checks"]["multimodal_decide_image"] = {
                    "ok": False,
                    "error": "Loaded vegaml object does not implement decide_image().",
                }
        except Exception as exc:
            report["checks"]["multimodal_decide_image"] = {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    # 5. Shared `.generate()` smoke test (System 2 on same weights!).
    if shared_model is not None and processor is not None:
        try:
            import torch

            t3 = time.perf_counter()
            messages = [
                {
                    "role": "user",
                    "content": "Trả lời đúng 1 chữ cái: 10BASE-T dùng cáp gì? A) Xoắn cặp B) Đồng trục",
                }
            ]
            inputs = processor.apply_chat_template(
                messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt"
            )
            if hasattr(inputs, "to"):
                inputs = inputs.to(shared_model.device)
            elif isinstance(inputs, dict):
                inputs = {k: v.to(shared_model.device) for k, v in inputs.items()}
            with torch.inference_mode(), suspend_forward_hooks(shared_model):
                gen = shared_model.generate(**inputs, max_new_tokens=24, do_sample=False)
            prompt_len = int(inputs["input_ids"].shape[-1])
            text = processor.decode(gen[0][prompt_len:], skip_special_tokens=True).strip()
            peak_gb = round(torch.cuda.max_memory_allocated() / (1024**3), 2) if torch.cuda.is_available() else 0.0
            report["checks"]["shared_system2_generate"] = {
                "ok": bool(text),
                "latency_ms": round((time.perf_counter() - t3) * 1000.0, 1),
                "sample_output": text,
                "peak_vram_gb": peak_gb,
            }
        except Exception as exc:
            report["checks"]["shared_system2_generate"] = {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    # Final verdict.
    core_ok = (
        report["checks"].get("load_and_share", {}).get("ok", False)
        and report["checks"].get("vietnamese_text_decide", {}).get("ok", False)
        and report["checks"].get("shared_system2_generate", {}).get("ok", False)
    )
    report["verdict"] = "PASS_UNIFIED_LAYA_0_5" if core_ok else "FAIL_CHECK_DETAILS"
    _save_and_print(report, args.out_json)
    return 0 if core_ok else 2


def _json_safe(obj):
    return json.loads(json.dumps(obj, default=str, ensure_ascii=False))


def _save_and_print(report: dict, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(report, indent=2, ensure_ascii=False)
    out_path.write_text(text, encoding="utf-8")
    print(text)
    print(f"\n==> VERDICT: {report['verdict']} (saved to {out_path})")


if __name__ == "__main__":
    raise SystemExit(main())
