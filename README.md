# Vietnamese Technology Assistant — baseline

A local-first retrieval-augmented question-answering app for Vietnamese technology
PDFs. It extracts selectable PDF text, OCRs scanned pages and embedded images, stores
text and embeddings in SQLite, and uses Ollama for local semantic search and answers.
It can answer normal or multiple-choice questions and shows the passages it retrieved.

## Requirements

- Python 3.10+
- Tesseract OCR with Vietnamese (`vie`) and English (`eng`) language data
- Ollama
- Enough memory for the configured local language model

On Debian/Ubuntu, install the system OCR engine and its language packs:

```bash
sudo apt update
sudo apt install tesseract-ocr tesseract-ocr-vie tesseract-ocr-eng
```

Install the Python dependencies and start the app:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ollama pull qwen2.5:7b
ollama pull nomic-embed-text
streamlit run app.py
```

Open the local Streamlit URL shown in the terminal. Use **Index the supplied hackathon
PDF** for the included document, or upload another PDF in the sidebar. Scanned pages
and text embedded in images need Tesseract; image OCR may take time for large documents.
The first indexing pass also computes local embeddings and can take time.

## Configuration

Set these environment variables before starting the app to change defaults:

| Variable | Default | Purpose |
| --- | --- | --- |
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Local Ollama server URL |
| `OLLAMA_CHAT_MODEL` | `qwen2.5:7b` | Local question-answering model |
| `OLLAMA_EMBED_MODEL` | `nomic-embed-text` | Local embedding model |
| `KNOWLEDGE_DB_PATH` | `data/knowledge.sqlite3` | SQLite database location |

PDF content, embeddings, questions, and answers stay local when using the default
Ollama setup. The SQLite database is local and is excluded from version control.

## Baseline limitations

- OCR quality depends on scan resolution, layout, and the installed Tesseract language
  data. Complex diagrams may need manual review.
- Retrieval uses cosine similarity over locally stored embeddings; this baseline does
  not yet provide reranking, hybrid keyword search, or user accounts.
- Answers are grounded in retrieved passages but can still be wrong. Check the shown
  source pages before relying on an answer.
