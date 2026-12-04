from io import BytesIO


def extract_pdf_pages(pdf_bytes: bytes, ocr_language: str = "vie+eng") -> list[tuple[int, str]]:
    try:
        import pymupdf
        import pytesseract
        from PIL import Image
    except ImportError as error:
        raise RuntimeError(
            "PDF processing dependencies are missing. Install the project requirements first."
        ) from error

    try:
        document = pymupdf.open(stream=pdf_bytes, filetype="pdf")
    except Exception as error:
        raise ValueError(f"Could not open this PDF: {error}") from error

    extracted_pages: list[tuple[int, str]] = []
    for page_number, page in enumerate(document, start=1):
        text_parts = [page.get_text("text").strip()]

        if len(text_parts[0]) < 40:
            pixmap = page.get_pixmap(dpi=220, alpha=False)
            page_image = Image.frombytes("RGB", (pixmap.width, pixmap.height), pixmap.samples)
            text_parts.append(_run_ocr(pytesseract, page_image, ocr_language))
        else:
            seen_images: set[int] = set()
            for image_info in page.get_images(full=True):
                xref = image_info[0]
                if xref in seen_images:
                    continue
                seen_images.add(xref)
                image_data = document.extract_image(xref)["image"]
                with Image.open(BytesIO(image_data)) as image:
                    text_parts.append(
                        _run_ocr(pytesseract, image.convert("RGB"), ocr_language)
                    )

        page_text = "\n".join(part for part in text_parts if part).strip()
        if page_text:
            extracted_pages.append((page_number, page_text))

    document.close()
    return extracted_pages


def _run_ocr(pytesseract, image, language: str) -> str:
    try:
        return pytesseract.image_to_string(image, lang=language).strip()
    except pytesseract.TesseractNotFoundError as error:
        raise RuntimeError(
            "Tesseract OCR is not installed. Install Tesseract with Vietnamese (vie) "
            "and English (eng) language data, then restart the app."
        ) from error
    except pytesseract.TesseractError as error:
        raise RuntimeError(
            f"Tesseract could not OCR this image with languages '{language}': {error}"
        ) from error
