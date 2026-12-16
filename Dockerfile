# Ubuntu 24.04 ships stable Python 3.12 (avoids Ubuntu 22.04's python3.11.0rc1 bug with torch._dynamo).
# CUDA 12.6 + PyTorch cu126 wheels run on any host NVIDIA driver >= 12.6 (incl. 12.9, T4/L4).
FROM nvidia/cuda:12.6.3-runtime-ubuntu24.04

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    VIRTUAL_ENV=/opt/venv \
    PATH="/opt/venv/bin:$PATH" \
    AI4I_PROFILE=dev_local \
    AI4I_OFFLINE=0 \
    HF_HOME=/root/.cache/huggingface

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 \
    python3-venv \
    python3-pip \
    tesseract-ocr \
    tesseract-ocr-vie \
    tesseract-ocr-eng \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/* \
    && python3 -m venv /opt/venv

WORKDIR /app

COPY requirements.txt requirements-gpu.txt ./
RUN pip install --upgrade pip && \
    pip install --index-url https://download.pytorch.org/whl/cu126 torch torchvision && \
    pip install --upgrade-strategy only-if-needed -r requirements-gpu.txt huggingface_hub

# Required by Triton to JIT-compile Qwen3.5's fast `kernels-community/fla` CUDA kernels
# (kept after pip install so cached Python/PyTorch layers are preserved).
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libc6-dev \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

COPY configs ./configs
COPY src ./src
COPY scripts ./scripts
COPY eval ./eval
COPY main.py app.py cli_infer.py knowledge_base.py ollama_client.py pdf_ingestion.py ./
COPY data/corpus ./data/corpus

RUN python scripts/build_index.py --profile dev_local --bm25-only

EXPOSE 9009

CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0", "--server.port=9009", "--server.headless=true"]
