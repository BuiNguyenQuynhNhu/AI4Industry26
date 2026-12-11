#!/usr/bin/env python3
"""Resumable offline OCR / VLM digitization script turning 271 scanned PNGs into structured Markdown."""

from __future__ import annotations

import argparse
import re
import sys
import time
from pathlib import Path

from PIL import Image

OCR_SYSTEM_PROMPT = (
    "Bạn là công cụ số hóa giáo trình kỹ thuật tiếng Việt chính xác tuyệt đối. "
    "Chuyển ảnh trang sách scan thành Markdown sạch:\n"
    "1. Giữ nguyên cấp tiêu đề (# Chương ..., ## Mục ..., ### Tiểu mục ...).\n"
    "2. Mọi BẢNG BIỂU viết thành bảng Markdown đầy đủ cột/hàng, thêm thẻ `[TABLE:pXXX_tN | img:page_XXX.png]` phía trên.\n"
    "3. Mọi CÔNG THỨC viết bằng LaTeX (`$...$` inline hoặc `$$...$$` block).\n"
    "4. Mọi HÌNH VẼ / SƠ ĐỒ / KHUNG DỮ LIỆU / BIỂU ĐỒ THỜI GIAN thêm thẻ `[FIGURE:pXXX_fN | img:page_XXX.png]` "
    "và mô tả ngắn cấu trúc, nhãn chữ, thứ tự trường bit/byte.\n"
    "5. KHÔNG tự bịa nội dung không có trên ảnh; giữ chính xác mã chuẩn (`10BASE-T`, `RS-485`, `PROFIBUS-DP`, `AS-i`, `µs`, `ms`, `kbps`, `Mbps`)."
)


def _page_num_from_path(path: Path) -> int:
    hit = re.search(r"(\d+)", path.stem)
    return int(hit.group(1)) if hit else 0


def _strip_markdown_fence(text: str) -> str:
    stripped = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL | re.IGNORECASE).strip()
    match = re.fullmatch(r"```(?:markdown|md)?\s*\n(.*?)\n```", stripped, flags=re.DOTALL | re.IGNORECASE)
    return match.group(1).strip() if match else stripped


def _decode_without_thinking(processor, token_ids) -> str:
    """Decode generated tokens while stripping any <think>...</think> block BEFORE special tokens vanish."""
    raw_special = str(processor.decode(token_ids, skip_special_tokens=False))
    if "</think>" in raw_special:
        after = raw_special.split("</think>")[-1]
        after = re.sub(r"<\|[^|]+?\|>", "", after)
        after = re.sub(r"</?think>", "", after, flags=re.IGNORECASE)
        return _strip_markdown_fence(after)
    return _strip_markdown_fence(str(processor.decode(token_ids, skip_special_tokens=True)))


def _detect_no_thinking_kwargs(processor) -> tuple[dict, str]:
    """Detect the exact kwarg that disables Qwen3/3.5 thinking on this transformers build."""
    sample = [{"role": "user", "content": "hi"}]
    for extra in ({"enable_thinking": False}, {"chat_template_kwargs": {"enable_thinking": False}}):
        try:
            rendered = str(
                processor.apply_chat_template(sample, add_generation_prompt=True, tokenize=False, **extra)
            )
        except TypeError:
            continue
        if "</think>" in rendered or not rendered.rstrip().endswith("<think>"):
            return extra, rendered[-40:].replace("\n", "\\n")
    return {}, ""


def _ocr_with_tesseract(img_path: Path, lang: str = "vie+eng") -> str:
    import pytesseract

    with Image.open(img_path) as img:
        text = pytesseract.image_to_string(img.convert("RGB"), lang=lang).strip()
    return text


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Convert extracted page PNGs into structured Markdown.")
    parser.add_argument("--images-dir", type=Path, default=Path("data/page_images/full"))
    parser.add_argument("--out-dir", type=Path, default=Path("data/corpus/pages"))
    parser.add_argument("--engine", choices=["qwen_vl", "tesseract"], default="qwen_vl")
    parser.add_argument("--model-id", default="Qwen/Qwen3.5-4B", help="HF model ID or local path for qwen_vl")
    parser.add_argument("--quantization", choices=["none", "4bit"], default="4bit")
    parser.add_argument("--max-new-tokens", type=int, default=1536)
    parser.add_argument("--repetition-penalty", type=float, default=1.08)
    parser.add_argument("--start-page", type=int, default=1)
    parser.add_argument("--end-page", type=int, default=9999)
    parser.add_argument("--overwrite", action="store_true", help="Overwrite non-verified existing .md files")
    args = parser.parse_args(argv)

    if not args.images_dir.is_dir():
        print(f"ERROR: Images directory not found: {args.images_dir}. Run extract_scan_images.py first.", file=sys.stderr)
        return 1

    args.out_dir.mkdir(parents=True, exist_ok=True)
    pngs = sorted(
        p for p in args.images_dir.glob("*.png") if args.start_page <= _page_num_from_path(p) <= args.end_page
    )
    if not pngs:
        print("No matching PNG files found.")
        return 0

    model = None
    processor = None
    template_extra_kwargs: dict = {}
    if args.engine == "qwen_vl":
        import torch
        from transformers import AutoModelForImageTextToText, AutoProcessor

        dtype = torch.bfloat16 if torch.cuda.is_available() and torch.cuda.is_bf16_supported() else torch.float16
        print(
            f"[ocr] Loading {args.model_id} (quantization={args.quantization}, dtype={dtype}, "
            f"cuda={torch.cuda.is_available()}) ...",
            flush=True,
        )
        t_load = time.perf_counter()
        kwargs = {"dtype": dtype, "device_map": "auto"}
        if args.quantization == "4bit":
            from transformers import BitsAndBytesConfig

            kwargs["quantization_config"] = BitsAndBytesConfig(
                load_in_4bit=True,
                bnb_4bit_compute_dtype=dtype,
                bnb_4bit_quant_type="nf4",
                bnb_4bit_use_double_quant=True,
            )
        processor = AutoProcessor.from_pretrained(args.model_id)
        model = AutoModelForImageTextToText.from_pretrained(args.model_id, **kwargs)
        template_extra_kwargs, tail = _detect_no_thinking_kwargs(processor)
        print(
            f"[ocr] Model ready in {time.perf_counter() - t_load:.1f}s "
            f"(no-think kwargs={template_extra_kwargs}, template tail={tail!r}).",
            flush=True,
        )

    total = len(pngs)
    written = 0
    skipped = 0
    t_run_start = time.perf_counter()
    for idx, img_path in enumerate(pngs, start=1):
        pnum = _page_num_from_path(img_path)
        md_path = args.out_dir / f"page_{pnum:03d}.md"
        if md_path.is_file():
            existing = md_path.read_text(encoding="utf-8")
            if "<!-- VERIFIED -->" in existing:
                skipped += 1
                continue  # Never overwrite human-verified pages!
            if not args.overwrite:
                skipped += 1
                continue

        t_page = time.perf_counter()
        gen_tokens = 0
        if args.engine == "tesseract":
            body = _ocr_with_tesseract(img_path)
        else:
            import torch

            with Image.open(img_path) as img:
                rgb = img.convert("RGB")
            user_prompt = (
                f"Số hóa NGUYÊN VĂN trang {pnum} (file ảnh `{img_path.name}`) sang Markdown theo đúng quy tắc."
            )
            messages = [
                {"role": "system", "content": OCR_SYSTEM_PROMPT},
                {"role": "user", "content": [{"type": "image", "image": rgb}, {"type": "text", "text": user_prompt}]},
            ]
            inputs = processor.apply_chat_template(
                messages,
                add_generation_prompt=True,
                tokenize=True,
                return_dict=True,
                return_tensors="pt",
                **template_extra_kwargs,
            ).to(model.device)
            with torch.inference_mode():
                out = model.generate(
                    **inputs,
                    max_new_tokens=args.max_new_tokens,
                    do_sample=False,
                    repetition_penalty=args.repetition_penalty,
                )
            gen_ids = out[0][inputs["input_ids"].shape[-1] :]
            gen_tokens = int(gen_ids.shape[-1])
            body = _decode_without_thinking(processor, gen_ids)
            del inputs, out
            if torch.cuda.is_available():
                torch.cuda.empty_cache()

        header = f"<!-- PAGE {pnum} | SOURCE {img_path.name} | ENGINE {args.engine} -->\n"
        md_path.write_text(header + body + "\n", encoding="utf-8")
        written += 1
        page_s = time.perf_counter() - t_page
        avg_s = (time.perf_counter() - t_run_start) / max(1, written)
        remaining = total - idx
        eta_min = (remaining * avg_s) / 60.0
        tok_info = f", {gen_tokens} tok" if args.engine == "qwen_vl" else ""
        print(
            f"[ocr {idx}/{total}] page_{pnum:03d}.md -> {len(body)} chars{tok_info} "
            f"in {page_s:.1f}s | avg {avg_s:.1f}s/page | ETA {eta_min:.1f}m",
            flush=True,
        )

    print(
        f"Finished: wrote {written} Markdown page(s) (skipped {skipped}) to {args.out_dir} "
        f"in {(time.perf_counter() - t_run_start) / 60.0:.1f}m.",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
