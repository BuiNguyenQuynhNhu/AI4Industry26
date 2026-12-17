#!/usr/bin/env python3
"""Resumable offline OCR / VLM digitization script turning 271 scanned PNGs into structured Markdown."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from PIL import Image
from tqdm import tqdm

OCR_SYSTEM_PROMPT = (
    "Bạn là công cụ số hóa giáo trình kỹ thuật tiếng Việt chính xác tuyệt đối. "
    "Chuyển ảnh trang sách scan thành Markdown sạch:\n"
    "1. Giữ nguyên cấp tiêu đề (# Chương ..., ## Mục ..., ### Tiểu mục ...).\n"
    "2. Mọi BẢNG BIỂU viết thành bảng Markdown đầy đủ cột/hàng, thêm thẻ `[TABLE:pXXX_tN | img:page_XXX.png]` phía trên.\n"
    "3. Mọi CÔNG THỨC viết bằng LaTeX (`$...$` inline hoặc `$$...$$` block).\n"
    "4. Mọi HÌNH VẼ / SƠ ĐỒ / KHUNG DỮ LIỆU / BIỂU ĐỒ THỜI GIAN thêm thẻ `[FIGURE:pXXX_fN | img:page_XXX.png]` "
    "và mô tả ngắn cấu trúc, nhãn chữ, thứ tự trường bit/byte.\n"
    "5. KHÔNG tự bịa nội dung không có trên ảnh; giữ chính xác mã chuẩn (`10BASE-T`, `RS-485`, `PROFIBUS-DP`, `AS-i`, `µs`, `ms`, `kbps`, `Mbps`).\n"
    "6. CHỈ xuất trực tiếp Markdown cuối cùng; KHÔNG viết phân tích, kế hoạch hay quá trình suy luận."
)


def _page_num_from_path(path: Path) -> int:
    hit = re.search(r"(\d+)", path.stem)
    return int(hit.group(1)) if hit else 0


def _strip_markdown_fence(text: str) -> str:
    stripped = text.strip()
    match = re.fullmatch(r"```(?:markdown|md)?\s*\n(.*?)\n```", stripped, flags=re.DOTALL | re.IGNORECASE)
    return match.group(1).strip() if match else stripped


_SPECIAL_TOKEN_RE = re.compile(r"<\|[^|>]+\|>")


def _apply_ocr_chat_template(processor, messages: list[dict]):
    kwargs = {"add_generation_prompt": True, "tokenize": True, "return_dict": True, "return_tensors": "pt"}
    try:
        # Qwen3.5 thinking mode is on by default; OCR needs only the final Markdown.
        return processor.apply_chat_template(messages, enable_thinking=False, **kwargs)
    except TypeError:
        return processor.apply_chat_template(messages, **kwargs)


def _decode_ocr_text(processor, token_ids) -> str:
    """Decode generated tokens, dropping any reasoning trace so only the final answer remains."""
    raw = processor.decode(token_ids, skip_special_tokens=False)
    if "</think>" in raw:
        raw = raw.rsplit("</think>", 1)[-1]
    elif "<think>" in raw:
        return ""  # generation stopped while still thinking: no final answer was produced
    return _SPECIAL_TOKEN_RE.sub("", raw).strip()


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
    if args.engine == "qwen_vl":
        import torch
        from transformers import AutoModelForImageTextToText, AutoProcessor

        dtype = torch.bfloat16 if torch.cuda.is_available() and torch.cuda.is_bf16_supported() else torch.float16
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

    written = 0
    for img_path in tqdm(pngs, desc=f"OCR ({args.engine})", unit="page"):
        pnum = _page_num_from_path(img_path)
        md_path = args.out_dir / f"page_{pnum:03d}.md"
        if md_path.is_file():
            existing = md_path.read_text(encoding="utf-8")
            if "<!-- VERIFIED -->" in existing:
                continue  # Never overwrite human-verified pages!
            if not args.overwrite:
                continue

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
            inputs = _apply_ocr_chat_template(processor, messages).to(model.device)
            with torch.inference_mode():
                out = model.generate(
                    **inputs,
                    max_new_tokens=args.max_new_tokens,
                    do_sample=False,
                    repetition_penalty=args.repetition_penalty,
                )
            body = _strip_markdown_fence(
                _decode_ocr_text(processor, out[0][inputs["input_ids"].shape[-1] :])
            )

        header = f"<!-- PAGE {pnum} | SOURCE {img_path.name} | ENGINE {args.engine} -->\n"
        md_path.write_text(header + body + "\n", encoding="utf-8")
        written += 1

    print(f"Finished: wrote {written} Markdown page(s) to {args.out_dir}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
