# AI4Industry Challenge 2026 — Unified Multimodal **RAG + Laya 0.5 (`vega-U`)**

Hệ thống **Dual-Process Multimodal RAG** vận hành **100% offline**, tổng tham số **`~5.35B – 5.92B ≤ 7.0B`**, dùng chung **1 instance `Qwen/Qwen3.5-4B`** (Apache 2.0, hỗ trợ đọc trực tiếp ảnh trang scan) cho cả:
- **System 1 — Laya 0.5 (`vegaml` / `vega-U`, ~14.3M + `port.safetensors`, Apache 2.0):** Query Router, Evidence Gate, Anytime MCQ Scorer (context 73K + `decide_image()`), Conformal Prediction Set, `abstain`/`unbound` flags, và RAG Judge kiểm chứng mệnh đề.
- **System 2 — Shared `Qwen/Qwen3.5-4B` + Python AST-Safe Sandbox:** Suy luận đa bước, đảo kiểm chứng câu phủ định, kiểm tra độc lập từng phương án câu *nhiều đáp án*, và sinh mã Python (*Program-of-Thought*) chạy trong subprocess cô lập (`-I`, timeout 2s) kèm so khớp đơn vị SI.
- **Anytime Watchdog `65s` / `90s`:** Tự động ngắt chờ System 2 và trả đáp án hiệu chỉnh từ Laya System 1 để **không bao giờ quá hạn 90 giây/câu**.

> Các file baseline gốc (`knowledge_base.py`, `pdf_ingestion.py`, `ollama_client.py`, `tests/test_knowledge_base.py`) vẫn được giữ nguyên tương thích.

---

## 1. Cấu trúc dự án

- `configs/` — 3 profile cấu hình: `dev_local.yaml` (RTX 3050 4 GB, `Qwen3.5-0.8B`), `comp_16gb.yaml` (T4 16 GB, `Qwen3.5-4B` 4-bit NF4), `comp_24gb.yaml` (L4/3090/4090 24 GB+, `Qwen3.5-4B` BF16).
- `data/corpus/` — `glossary.json` (từ điển song ngữ Việt–Anh & chuẩn hóa OCR), `formula_registry.json` (kho công thức bus công nghiệp), và `pages/page_XXX.md` (sau khi số hóa).
- `src/` — `config.py`, `schemas.py`, `calibration.py` (Temperature Scaling, ECE, Split Conformal), `sandbox.py` (AST-safe subprocess + so khớp đơn vị), `text_utils.py`, `chunking.py` (Parent–Child không cắt bảng), `retrieval.py` (SQLite FTS5 + `bge-m3` Dense/Sparse + RRF + Reranker), `engine/` (`UnifiedQwenVegaEngine` + `MockDualEngine`), `pipeline.py`.
- `scripts/` — `extract_scan_images.py`, `ocr_pages.py`, `build_index.py`, `probe_vegau.py`, `attach_and_calibrate.py`, `verify_compliance.py`.
- `notebooks/` — `colab_pipeline.ipynb` (chạy 1-click toàn bộ Pha Offline trên Google Colab T4/L4).
- `eval/` — `sample_questions.jsonl`, `run_eval.py`.
- `main.py` — **Điểm chạy duy nhất** (tự nhận diện VRAM GPU chọn profile, tách subprocess giải phóng VRAM giữa các bước, dùng trực tiếp trên Kaggle/Colab/Server không cần notebook).
- `cli_infer.py` & `app.py` — Giao diện dòng lệnh & Streamlit thi đấu (đếm thời gian 90s, Conformal set, sandbox output, ảnh trang scan).

---

## 2. Cài đặt nhanh

> **Lưu ý Python:** Các wheel GPU (`torch==2.6.0+cu126`, `torchvision==0.21.0+cu126`, `torchaudio==2.6.0+cu126`) chỉ có bản dựng cho **Python 3.10–3.13** (đã pin Python 3.12 trong `Dockerfile`); **Python 3.14+ sẽ không cài được** và `main.py` sẽ báo lỗi rõ ràng trước khi gọi `pip`. `requirements-gpu.txt` đã tự khai báo `--extra-index-url https://download.pytorch.org/whl/cu126` nên cài trực tiếp được bằng một lệnh, và luôn ghim `torchaudio` cùng phiên bản với `torch` để tránh lỗi ABI `undefined symbol: aoti_torch_abi_version` khi môi trường có sẵn `torchaudio` cũ hơn/mới hơn.

```bash
# Laptop dev / test nhẹ (không cần GPU weights):
pip install -r requirements.txt

# Cloud GPU (Colab / Kaggle T4 16GB, L4 24GB) — Python 3.10–3.13 (khuyến nghị 3.12):
pip install -r requirements-gpu.txt
```

---

## 3. Quy trình thực thi (1 lệnh với `main.py` — Kaggle / Colab / Server)

```bash
# Chạy trọn gói từ đầu đến cuối (tự chọn comp_16gb/comp_24gb):
python main.py all --install-gpu --export-zip ai4i_artifacts.zip

# Chạy thử nhanh 20 trang đầu (bỏ qua align vì attach cần >= 100 chunks):
python main.py all --install-gpu --end-page 20 --skip align

# Hoặc chạy lẻ từng bước:
python main.py setup --install-gpu
python main.py extract
python main.py probe --preset 4b
python main.py download
python main.py ocr --start-page 1 --end-page 271
python main.py index
python main.py align --val-jsonl eval/val_cal.jsonl
python main.py verify
python main.py eval --ablation
python main.py ask "Chuẩn mạng nào dùng cấu trúc hình sao và cáp xoắn cặp? a) 10BASE-T b) 10BASE2 c) 10BASE5 d) Token Ring"
python main.py ui
```

<details>
<summary>Hoặc gọi trực tiếp từng script bên dưới</summary>

### Bước 1 — Trích 271 ảnh trang scan lossless (không giảm nét từ JBIG2 `2550×3520`)
```bash
python scripts/extract_scan_images.py --pdf data/Data-AI4I-Hackathon.pdf --out-dir data/page_images/full --max-side 1280
# Tùy chọn lưu thêm bản gốc full-res để crop bảng/sơ đồ:
python scripts/extract_scan_images.py --raw-dir data/page_images/raw --max-side 1280
```

### Bước 2 — Chạy Go/No-Go Gate cho Laya 0.5 (`vega-U`) + Shared `Qwen/Qwen3.5-4B` (trên Cloud GPU)
```bash
python scripts/probe_vegau.py --preset 4b --sample-image data/page_images/full/page_010.png
```
- Kiểm tra verdict **`PASS_UNIFIED_LAYA_0_5`** trong `eval/outputs/probe_vegau_report.json`.

### Bước 3 — Số hóa 271 trang sang Markdown có cấu trúc + Rà soát thủ công
```bash
python scripts/ocr_pages.py --engine qwen_vl --model-id Qwen/Qwen3.5-4B --quantization 4bit
# Thêm `<!-- VERIFIED -->` ở đầu file `page_XXX.md` sau khi team kiểm tra để script không bao giờ ghi đè.
```

### Bước 4 — Build Hybrid Index sẵn (`FTS5` + `BGE-M3` + `FAISS`)
```bash
python scripts/build_index.py --profile comp_16gb
# Hoặc chạy thử BM25 thuần không cần GPU:
python scripts/build_index.py --profile dev_local --bm25-only
```

### Bước 5 — Align miền giáo trình (`vegaml.attach`) & Calibrate (Temperature + Conformal)
```bash
python scripts/attach_and_calibrate.py --profile comp_16gb --val-jsonl eval/val_cal.jsonl --alpha 0.05
```

### Bước 6 — Chạy đánh giá, kiểm tra hợp lệ `≤ 7B`, và thi đấu
```bash
# Kiểm tra ngân sách tham số (ước tính tĩnh hoặc đo exact runtime):
python scripts/verify_compliance.py --profile comp_16gb --static-only
python scripts/verify_compliance.py --profile comp_16gb

# Chạy suy luận CLI (hoặc thêm --mock để chạy thử không cần GPU):
python cli_infer.py --profile comp_16gb --question "Chuẩn mạng nào dùng cấu trúc hình sao và cáp xoắn cặp? a) 10BASE-T b) 10BASE2 c) 10BASE5 d) Token Ring"
python cli_infer.py --profile comp_16gb --input-jsonl eval/sample_questions.jsonl --output-jsonl eval/outputs/preds.jsonl

# Đánh giá & Ablation:
python eval/run_eval.py --profile comp_16gb --dataset eval/gold_test.jsonl

# Chạy giao diện thi đấu Streamlit:
streamlit run app.py
```

</details>

### Bước 7 — Chạy bằng Docker (một service, cổng 9009)
```bash
# Đăng nhập Docker Hub (nếu chưa đăng nhập)
docker login -u nhu9889

# Tạo tunnel network nếu chưa có (network dùng chung bên ngoài Compose)
docker network inspect tunnel-net >/dev/null 2>&1 || docker network create tunnel-net

# Build và push cùng lúc hai tag latest + v1.0.3
docker compose build --push app

# Tải image từ Docker Hub và chạy UI: http://localhost:9009
docker compose pull app
docker compose up -d

# Xem log
docker compose logs -f app

# Dừng service (model cache vẫn được giữ trong named volume hf-cache)
docker compose down
```

Release: `nhu9889/ai4industry:v1.0.3` (cũng có tag `latest`). PyTorch được pin ở bản CUDA 12.6 để tránh
image tăng kích thước do tự động cài các phiên bản CUDA mới hơn.
Service được nối vào external Docker network `tunnel-net` với DNS alias mặc định `ai4industry-9009`.
Có thể đặt `TUNNEL_DOMAIN` trong môi trường hoặc file `.env` cạnh Compose để đổi alias theo tunnel đang dùng.

Khi container chạy lần đầu, entrypoint trích xuất tất cả trang của PDF rồi OCR bằng Qwen-VL
(`Qwen/Qwen3.5-4B`, 4-bit) trên GPU, sau đó tạo lại BM25 index và mới khởi động UI. Compose cấp GPU bằng
`gpus: all`; host cần NVIDIA Container Toolkit và GPU tương thích (ví dụ L40). Có thể đổi model hoặc lượng tử
qua `OCR_MODEL_ID` và `OCR_QUANTIZATION`. Lần đầu có thể mất nhiều thời gian; theo dõi bằng
`docker compose logs -f app`. Các trang ảnh, Markdown OCR, index và dấu hoàn tất OCR được lưu trong named volumes,
nên restart hoặc recreate container không chạy OCR lại. Không dùng `docker compose down -v` nếu muốn giữ dữ liệu OCR.
Nếu lần đầu bị gián đoạn, lần khởi động kế tiếp tiếp tục trên các file đã tạo và chỉ đánh dấu hoàn tất sau khi
build index thành công. Model `Qwen/Qwen3.5-0.8B` được tải từ Hugging Face khi UI khởi tạo lần đầu và cache trong
volume `hf-cache`; lần sau dùng lại cache. Image cần mạng ở lần tải model đầu, không phải image air-gapped.

---

## 4. Chạy kiểm thử đơn vị (Unit Tests)
```bash
python -m unittest discover -s tests -v
```
