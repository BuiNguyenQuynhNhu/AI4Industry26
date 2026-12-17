FROM nhu9889/ai4industry:v1.0.3

ENV AI4I_PROFILE=comp_l40 \
    AI4I_OFFLINE=1 \
    HF_HUB_OFFLINE=1 \
    TRANSFORMERS_OFFLINE=1

WORKDIR /app

COPY configs ./configs
COPY src ./src
COPY scripts ./scripts
COPY eval ./eval
COPY main.py app.py cli_infer.py knowledge_base.py ollama_client.py pdf_ingestion.py ./
COPY models/Qwen3.5-4B ./models/Qwen3.5-4B
COPY models/bge-m3 ./models/bge-m3
COPY models/bge-reranker-v2-m3 ./models/bge-reranker-v2-m3
COPY models/qwen35-4b-port ./models/qwen35-4b-port
COPY data/corpus ./data/corpus
COPY data/page_images ./data/page_images
COPY data/index ./data/index
COPY data/Data-AI4I-Hackathon.pdf ./data/Data-AI4I-Hackathon.pdf

EXPOSE 9009

ENTRYPOINT ["sh", "scripts/docker-entrypoint.sh"]
