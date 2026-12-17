#!/bin/sh
set -eu

pdf_path=/app/data/Data-AI4I-Hackathon.pdf
images_dir=/app/data/page_images/full
pages_dir=/app/data/corpus/pages
index_dir=/app/data/index
state_dir=/var/lib/ai4industry
complete_marker="$state_dir/full-pdf-ocr-complete"

mkdir -p "$state_dir" "$images_dir" "$pages_dir" "$index_dir"

page_count=$(find "$pages_dir" -maxdepth 1 -type f -name 'page_*.md' | wc -l | tr -d ' ')
image_count=$(find "$images_dir" -maxdepth 1 -type f -name 'page_*.png' | wc -l | tr -d ' ')
index_ready=no
if [ -f "$index_dir/knowledge.sqlite3" ]; then
    index_ready=yes
fi

if [ "$page_count" -ge 271 ] && [ "$image_count" -ge 271 ] && [ "$index_ready" = "yes" ]; then
    mkdir -p "$state_dir"
    touch "$complete_marker"
    echo "Preprocessed OCR corpus and index found; skipping extraction and OCR."
elif [ ! -f "$complete_marker" ]; then
    if [ ! -f "$pdf_path" ]; then
        echo "ERROR: source PDF not found: $pdf_path" >&2
        exit 1
    fi

    echo "First start: extracting all pages from $pdf_path"
    python scripts/extract_scan_images.py \
        --pdf "$pdf_path" \
        --out-dir "$images_dir"

    echo "First start: OCR all extracted pages with ${OCR_ENGINE:-tesseract}"
    python scripts/ocr_pages.py \
        --images-dir "$images_dir" \
        --out-dir "$pages_dir" \
        --engine "${OCR_ENGINE:-tesseract}" \
        --model-id "${OCR_MODEL_ID:-Qwen/Qwen3.5-4B}" \
        --quantization "${OCR_QUANTIZATION:-4bit}" \
        --start-page 1 \
        --end-page 9999

    echo "First start: building the search index from the complete OCR corpus"
    python scripts/build_index.py \
        --profile "${AI4I_PROFILE:-dev_local}" \
        --corpus-dir "$pages_dir" \
        --index-dir "$index_dir" \
        --bm25-only

    touch "$complete_marker"
    echo "Full-PDF OCR and index build completed."
else
    echo "Full-PDF OCR already completed; starting the app without re-running OCR."
fi

exec streamlit run app.py \
    --server.address=0.0.0.0 \
    --server.port=9009 \
    --server.headless=true
