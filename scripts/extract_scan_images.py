#!/usr/bin/env python3
"""Extract lossless embedded scan images (e.g. JBIG2 2550x3520) from the hackathon PDF."""

from __future__ import annotations

import argparse
import json
import sys
from io import BytesIO
from pathlib import Path

import pymupdf
from PIL import Image, ImageOps
from tqdm import tqdm


def parse_page_spec(spec: str | None, total_pages: int) -> list[int]:
    if not spec:
        return list(range(1, total_pages + 1))
    pages: list[int] = []
    seen: set[int] = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            lo_s, hi_s = part.split("-", 1)
            lo = max(1, int(lo_s))
            hi = min(total_pages, int(hi_s))
            rng = range(lo, hi + 1)
        else:
            p = int(part)
            if not (1 <= p <= total_pages):
                raise ValueError(f"Page {p} out of range 1..{total_pages}.")
            rng = [p]
        for p in rng:
            if p not in seen:
                seen.add(p)
                pages.append(p)
    return pages


def _extract_native_page_image(
    doc: pymupdf.Document,
    page: pymupdf.Page,
    fallback_dpi: int,
    *,
    apply_cropbox: bool = True,
) -> tuple[Image.Image, str]:
    images = page.get_images(full=True)
    if len(images) == 1 and page.rotation == 0:
        xref = images[0][0]
        try:
            rects_with_mat = page.get_image_rects(xref, transform=True)
            if apply_cropbox and len(rects_with_mat) == 1:
                rect, mat = rects_with_mat[0]
                has_skew = abs(mat.b) > 0.5 or abs(mat.c) > 0.5
                pr = page.rect
                has_crop = (
                    rect.x0 < pr.x0 - 2.0
                    or rect.y0 < pr.y0 - 2.0
                    or rect.x1 > pr.x1 + 2.0
                    or rect.y1 > pr.y1 + 2.0
                )
                if has_skew:
                    # PDF carries per-page deskew matrix + CropBox; render at native ~300 DPI so text is straight & border-free.
                    pix = page.get_pixmap(dpi=fallback_dpi, colorspace=pymupdf.csGRAY, alpha=False)
                    img = Image.frombytes("L", (pix.width, pix.height), pix.samples)
                    return img, f"deskewed_cropbox:{fallback_dpi}dpi:{img.width}x{img.height}"
                extracted = doc.extract_image(xref)
                img = Image.open(BytesIO(extracted["image"]))
                img.load()
                raw_size = f"{img.width}x{img.height}"
                ext = extracted.get("ext", "?")
                if has_crop and mat.a > 0 and mat.d > 0 and rect.width > 0 and rect.height > 0:
                    u0 = max(0.0, (pr.x0 - rect.x0) / rect.width)
                    u1 = min(1.0, (pr.x1 - rect.x0) / rect.width)
                    v0 = max(0.0, (pr.y0 - rect.y0) / rect.height)
                    v1 = min(1.0, (pr.y1 - rect.y0) / rect.height)
                    if (u1 - u0) > 0.15 and (v1 - v0) > 0.15:
                        img = img.crop(
                            (
                                int(round(u0 * img.width)),
                                int(round(v0 * img.height)),
                                int(round(u1 * img.width)),
                                int(round(v1 * img.height)),
                            )
                        )
                        return img, f"native_cropped:{ext}:{raw_size}->{img.width}x{img.height}"
                return img, f"native:{ext}:{raw_size}"
            extracted = doc.extract_image(xref)
            img = Image.open(BytesIO(extracted["image"]))
            img.load()
            return img, f"native:{extracted.get('ext', '?')}:{img.width}x{img.height}"
        except Exception:
            pass
    pix = page.get_pixmap(dpi=fallback_dpi, colorspace=pymupdf.csGRAY, alpha=False)
    img = Image.frombytes("L", (pix.width, pix.height), pix.samples)
    return img, f"rendered:{fallback_dpi}dpi:{img.width}x{img.height}"


def _prepare_grayscale(img: Image.Image, max_side: int) -> Image.Image:
    gray = img.convert("L")
    # Check center 50% only so dark scanner margins never cause false inversion.
    extrema = gray.getextrema()
    if extrema == (0, 255):
        import numpy as np

        w, h = gray.size
        center = gray.crop((w // 4, h // 4, max(w // 4 + 1, 3 * w // 4), max(h // 4 + 1, 3 * h // 4)))
        mean_val = float(np.asarray(center.resize((64, 64))).mean())
        if mean_val < 90:
            gray = ImageOps.invert(gray)
    w, h = gray.size
    longest = max(w, h)
    if max_side > 0 and longest > max_side:
        scale = max_side / float(longest)
        gray = gray.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.Resampling.LANCZOS)
    return gray


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Extract lossless/resized page images from scanned PDF.")
    parser.add_argument("--pdf", type=Path, default=Path("data/Data-AI4I-Hackathon.pdf"))
    parser.add_argument("--out-dir", type=Path, default=Path("data/page_images/full"))
    parser.add_argument("--raw-dir", type=Path, default=None, help="Optional directory to also save full-res lossless PNGs")
    parser.add_argument("--max-side", type=int, default=1280, help="Max edge (px) for inference page PNGs (0=keep full)")
    parser.add_argument("--fallback-dpi", type=int, default=300, help="Fallback render DPI if page has != 1 embedded image")
    parser.add_argument("--pages", default=None, help="Optional subset, e.g. '1-5' or '1,10,142-145'")
    parser.add_argument("--no-cropbox", action="store_true", help="Disable PDF CropBox margin removal")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args(argv)

    if not args.pdf.is_file():
        print(f"ERROR: PDF not found: {args.pdf}", file=sys.stderr)
        return 1

    args.out_dir.mkdir(parents=True, exist_ok=True)
    if args.raw_dir:
        args.raw_dir.mkdir(parents=True, exist_ok=True)

    doc = pymupdf.open(args.pdf)
    selected_pages = parse_page_spec(args.pages, len(doc))
    manifest: list[dict] = []
    total_bytes = 0

    for page_num in tqdm(selected_pages, desc="Extracting pages", unit="page"):
        out_path = args.out_dir / f"page_{page_num:03d}.png"
        if out_path.is_file() and not args.overwrite and args.raw_dir is None:
            size = out_path.stat().st_size
            total_bytes += size
            manifest.append({"page": page_num, "file": out_path.name, "bytes": size, "status": "cached"})
            continue

        page = doc[page_num - 1]
        img, origin = _extract_native_page_image(
            doc, page, args.fallback_dpi, apply_cropbox=not args.no_cropbox
        )
        if args.raw_dir is not None:
            raw_path = args.raw_dir / f"page_{page_num:03d}.png"
            if args.overwrite or not raw_path.is_file():
                img.save(raw_path, format="PNG", optimize=True)

        processed = _prepare_grayscale(img, args.max_side)
        processed.save(out_path, format="PNG", optimize=True)
        size = out_path.stat().st_size
        total_bytes += size
        manifest.append(
            {
                "page": page_num,
                "file": out_path.name,
                "origin": origin,
                "output_size": f"{processed.width}x{processed.height}",
                "bytes": size,
                "selectable_text_chars": len(page.get_text("text").strip()),
            }
        )

    doc.close()
    manifest_path = args.out_dir.parent / "manifest.json"
    manifest_path.write_text(
        json.dumps(
            {
                "pdf": str(args.pdf),
                "extracted_pages": len(manifest),
                "max_side": args.max_side,
                "total_mb": round(total_bytes / (1024 * 1024), 2),
                "pages": manifest,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    print(
        f"Done: extracted {len(manifest)} page(s) to {args.out_dir} "
        f"({total_bytes / (1024 * 1024):.2f} MB). Manifest: {manifest_path}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
