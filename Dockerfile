FROM python:3.12-slim-bookworm

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    VIRTUAL_ENV=/opt/venv \
    PATH="/opt/venv/bin:$PATH" \
    AI4I_PROFILE=comp_l40 \
    AI4I_OFFLINE=0 \
    HF_HOME=/root/.cache/huggingface

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    tesseract-ocr \
    tesseract-ocr-vie \
    tesseract-ocr-eng \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/* \
    && python -m venv /opt/venv

WORKDIR /app

COPY requirements.txt requirements-gpu.txt ./
RUN pip install --upgrade pip && \
    pip install --index-url https://download.pytorch.org/whl/cu126 \
        torch==2.6.0+cu126 torchvision==0.21.0+cu126 torchaudio==2.6.0+cu126 && \
    pip install --upgrade-strategy only-if-needed -r requirements-gpu.txt huggingface_hub

COPY configs ./configs
COPY src ./src
COPY scripts ./scripts
COPY eval ./eval
COPY main.py app.py cli_infer.py knowledge_base.py ollama_client.py pdf_ingestion.py ./
COPY data/corpus ./data/corpus
COPY data/page_images ./data/page_images
COPY data/index ./data/index
COPY data/Data-AI4I-Hackathon.pdf ./data/Data-AI4I-Hackathon.pdf

EXPOSE 9009

ENTRYPOINT ["sh", "scripts/docker-entrypoint.sh"]
