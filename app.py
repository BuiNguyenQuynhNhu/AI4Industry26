import os
from pathlib import Path

import streamlit as st

from knowledge_base import KnowledgeBase
from ollama_client import OllamaClient, OllamaError
from pdf_ingestion import extract_pdf_pages


ROOT = Path(__file__).resolve().parent
DATABASE_PATH = Path(os.getenv("KNOWLEDGE_DB_PATH", ROOT / "data" / "knowledge.sqlite3"))

st.set_page_config(page_title="Vietnamese Technology Assistant", page_icon="📚")
st.title("Vietnamese Technology Assistant")
st.caption("Index local PDF documents, then ask questions grounded in their content.")

client = OllamaClient()
knowledge_base = KnowledgeBase(DATABASE_PATH)

with st.sidebar:
    st.header("Local setup")
    st.write(f"Chat model: `{client.chat_model}`")
    st.write(f"Embedding model: `{client.embedding_model}`")
    st.write(f"Indexed PDFs: **{knowledge_base.document_count()}**")
    st.write(f"Text chunks: **{knowledge_base.chunk_count()}**")

    if st.button("Check Ollama connection"):
        try:
            models = client.installed_models()
            missing = [
                model
                for model in (client.chat_model, client.embedding_model)
                if not any(item == model or item.startswith(f"{model.split(':')[0]}:") for item in models)
            ]
            if missing:
                st.warning(f"Models not found: {', '.join(missing)}")
            else:
                st.success("Ollama is ready and both models are installed.")
        except OllamaError as error:
            st.error(str(error))

    st.divider()
    st.subheader("Add a PDF")
    uploaded_file = st.file_uploader("Choose a PDF file", type=["pdf"])
    sample_path = ROOT / "data" / "Data-AI4I-Hackathon.pdf"

    if sample_path.is_file() and st.button("Index the supplied hackathon PDF"):
        try:
            with st.spinner("Extracting text and creating local embeddings..."):
                pages = extract_pdf_pages(sample_path.read_bytes())
                count = knowledge_base.add_document(
                    sample_path.name, pages, client.embed
                )
            st.success(f"Indexed {count} text chunks from {len(pages)} pages.")
        except (OSError, RuntimeError, ValueError, OllamaError) as error:
            st.error(str(error))

    if uploaded_file and st.button("Index uploaded PDF"):
        try:
            with st.spinner("Extracting text and creating local embeddings..."):
                pages = extract_pdf_pages(uploaded_file.getvalue())
                count = knowledge_base.add_document(uploaded_file.name, pages, client.embed)
            st.success(f"Indexed {count} text chunks from {len(pages)} pages.")
        except (RuntimeError, ValueError, OllamaError) as error:
            st.error(str(error))

st.subheader("Ask a question")
if "history" not in st.session_state:
    st.session_state.history = []

for turn in st.session_state.history:
    with st.chat_message("user"):
        st.markdown(turn["question"])
    with st.chat_message("assistant"):
        st.markdown(turn["answer"])

question = st.chat_input("Ask in Vietnamese or English, including a multiple-choice question...")
if question:
    if knowledge_base.chunk_count() == 0:
        st.warning("Index at least one PDF before asking a question.")
    else:
        with st.chat_message("user"):
            st.markdown(question)
        try:
            with st.spinner("Searching your local documents..."):
                results = knowledge_base.search(client.embed([question])[0], limit=5)
                context = "\n\n".join(
                    f"[{item['source']} p.{item['page']}]\n{item['text']}"
                    for item in results
                )
                answer = client.answer(question, context)
            with st.chat_message("assistant"):
                st.markdown(answer)
                with st.expander("Retrieved passages"):
                    for item in results:
                        st.markdown(
                            f"**{item['source']} — page {item['page']} "
                            f"(similarity {item['score']:.2f})**"
                        )
                        st.write(item["text"])
            st.session_state.history.append({"question": question, "answer": answer})
        except (OllamaError, ValueError) as error:
            st.error(str(error))
