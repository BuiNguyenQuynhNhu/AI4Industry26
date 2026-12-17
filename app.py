"""AI4Industry Challenge 2026 — Competition UI (Unified RAG + Laya 0.5 vega-U + Qwen3.5-4B)."""

from __future__ import annotations

import os
from pathlib import Path

import streamlit as st

from src.config import detect_auto_profile, load_config
from src.pipeline import build_pipeline_from_config
from src.text_utils import parse_mcq_text

ROOT = Path(__file__).resolve().parent

st.set_page_config(
    page_title="AI4Industry 2026 — RAG + Laya 0.5",
    page_icon="🏭",
    layout="wide",
)
st.title("🏭 Trợ lý Kỹ thuật Công nghiệp — Unified RAG + Laya 0.5")
st.caption(
    "Dual-Process Multimodal RAG: System 1 (Laya 0.5 / vega-U) + System 2 (Shared Qwen3.5) "
    "+ Python Sandbox · Offline · ≤ 7B tham số · Watchdog chống quá 90s"
)


@st.cache_resource(show_spinner="Đang nạp Hybrid Index & Shared Qwen3.5 / Laya 0.5...")
def _get_pipeline(profile_name: str, use_mock: bool, use_dense: bool):
    cfg = load_config(profile_name, root=ROOT)
    return cfg, build_pipeline_from_config(cfg, mock=use_mock, load_dense_models=use_dense)


with st.sidebar:
    st.header("Cấu hình thi đấu")
    _env_prof = os.getenv("AI4I_PROFILE", "auto").strip()
    _default_prof = detect_auto_profile() if _env_prof.lower() in {"", "auto"} else _env_prof
    _prof_opts = ["comp_l40", "comp_16gb", "comp_24gb", "dev_local"]
    profile = st.selectbox(
        "Profile phần cứng",
        options=_prof_opts,
        index=_prof_opts.index(_default_prof) if _default_prof in _prof_opts else 2,
    )
    mode = st.radio(
        "Chế độ trả lời",
        options=["accuracy", "fast"],
        format_func=lambda m: "Accuracy-First (Thi đấu)" if m == "accuracy" else "Fast-Path (Ưu tiên tốc độ)",
    )
    use_mock = st.checkbox("Chế độ Mock (test không cần GPU weights)", value=False)
    use_dense = st.checkbox("Dùng BGE-M3 + Reranker", value=not use_mock, disabled=use_mock)

    try:
        cfg, pipeline = _get_pipeline(profile, use_mock, use_dense)
        enable_visual = st.checkbox(
            "Đọc ảnh trang scan (Visual — cần ≥ 6 GB VRAM)",
            value=cfg.pipeline.enable_visual_escalation,
        )
        cfg.pipeline.enable_visual_escalation = enable_visual
        stats = pipeline.index.stats()
        st.divider()
        st.subheader("Trạng thái hệ thống")
        st.write(f"Backend: **`{cfg.engine.backend}`** (`{cfg.variant}`)")
        st.write(f"Reader: `{cfg.engine.reader_model_id}`")
        st.write(f"Watchdog: **`{cfg.pipeline.watchdog_seconds:.0f}s`** / `{cfg.pipeline.match_limit_seconds:.0f}s`")
        st.write(
            f"Index: **{stats['pages']}** trang · **{stats['parents']}** parent · **{stats['children']}** child"
        )
        if stats["children"] == 0:
            st.warning("Chưa có index. Chạy `python scripts/build_index.py` sau khi số hóa `data/corpus/pages/*.md`.")
    except Exception as exc:
        st.error(f"Không khởi tạo được pipeline: {exc}")
        st.stop()

col_input, col_result = st.columns([1.05, 1.25], gap="large")

with col_input:
    st.subheader("Nhập câu hỏi trắc nghiệm")
    format_choice = st.selectbox(
        "Định dạng đáp án (tự nhận diện hoặc ép cứng)",
        options=["AUTO", "SINGLE", "MULTI", "TRUE_FALSE"],
        format_func=lambda x: {
            "AUTO": "Tự động (Laya #1 Router)",
            "SINGLE": "Một đáp án (Single-choice)",
            "MULTI": "Nhiều đáp án (Multi-select)",
            "TRUE_FALSE": "Đúng / Sai (True/False)",
        }[x],
    )
    raw_question = st.text_area(
        "Dán câu hỏi + các phương án (a/b/c/d)",
        height=200,
        placeholder=(
            "Chuẩn mạng nào sau đây sử dụng cấu trúc mạng hình sao và cáp xoắn cặp?\n"
            "a) 10BASE-T\nb) 10BASE2\nc) 10BASE5\nd) Token Ring"
        ),
    )
    uploaded_img = st.file_uploader("Đính kèm ảnh đề bài (nếu có sơ đồ trong câu hỏi)", type=["png", "jpg", "jpeg"])
    run_btn = st.button("🚀 Suy luận & Chọn đáp án", type="primary", use_container_width=True)

with col_result:
    st.subheader("Kết quả & Bằng chứng đối chiếu")
    if run_btn:
        if not raw_question.strip():
            st.warning("Vui lòng nhập nội dung câu hỏi.")
        else:
            extra_imgs: list[str] = []
            if uploaded_img is not None:
                tmp_dir = ROOT / "data" / "index" / "_uploads"
                tmp_dir.mkdir(parents=True, exist_ok=True)
                img_path = tmp_dir / uploaded_img.name
                img_path.write_bytes(uploaded_img.getvalue())
                extra_imgs.append(str(img_path))

            q_input = parse_mcq_text(
                raw_question,
                question_id="ui_live",
                format_hint=None if format_choice == "AUTO" else format_choice,
            )
            q_input.image_paths.extend(extra_imgs)

            with st.spinner(f"Đang chạy Hybrid RAG + Laya 0.5 / {cfg.engine.reader_model_id}..."):
                result = pipeline.answer(q_input, mode=mode)

            # Latency progress bar against 90s match limit.
            ratio = min(1.0, result.elapsed_seconds / cfg.pipeline.match_limit_seconds)
            st.progress(ratio, text=f"Thời gian xử lý: {result.elapsed_seconds:.2f}s / {cfg.pipeline.match_limit_seconds:.0f}s")

            m1, m2, m3, m4 = st.columns(4)
            m1.metric("ĐÁP ÁN", result.answer_text or "—")
            m2.metric("Độ tin cậy", f"{result.confidence:.1%}")
            m3.metric("Loại / Dạng", f"{result.q_type} · {result.q_format}")
            m4.metric("Nhánh chạy", result.path_taken)

            badges = []
            if result.has_negation:
                badges.append("⚠️ **Câu PHỦ ĐỊNH** (đã đảo kiểm chứng)")
            if result.crag_retried:
                badges.append("🔁 **CRAG Retry** (đã truy xuất bổ sung)")
            if result.critique_triggered:
                badges.append("🛡️ **RAG Judge Critique** (đã phản biện & đọc lại)")
            if result.used_images:
                badges.append(f"🖼️ **Visual Grounding** ({len(result.used_images)} ảnh scan)")
            if badges:
                st.info("  |  ".join(badges))

            st.markdown("#### Giải thích & Trích dẫn")
            st.markdown(result.explanation)
            st.write(f"**Trang trích dẫn:** {result.cited_pages}")

            if result.system1:
                with st.expander("⚡ System 1 — Laya 0.5 (vega-U) Calibrated Probabilities", expanded=True):
                    st.write(
                        f"Conformal set: **`{result.system1.conformal_set}`** · "
                        f"`abstain={result.system1.abstain}` · `unbound={result.system1.unbound}` · "
                        f"latency `{result.system1.latency_ms:.0f} ms`"
                    )
                    st.json({"system1_probs": result.system1.option_probs, "fused_scores": result.fused_scores})

            if result.system2 and result.system2.python_code:
                with st.expander("🧮 System 2 — Python AST-Safe Sandbox (Program-of-Thought)", expanded=True):
                    st.code(result.system2.python_code, language="python")
                    if result.system2.sandbox:
                        st.json(
                            {
                                "ok": result.system2.sandbox.ok,
                                "value": result.system2.sandbox.value,
                                "unit": result.system2.sandbox.unit,
                                "matched_option": result.system2.sandbox.matched_option,
                                "error": result.system2.sandbox.error,
                            }
                        )

            if result.judge:
                with st.expander("⚖️ RAG Judge — Kiểm chứng mệnh đề"):
                    st.write(f"Supported prob: **`{result.judge.supported_prob:.2f}`** · `rejected={result.judge.rejected}`")
                    for claim, score in result.judge.claim_scores:
                        st.write(f"- `{score:.2f}` — {claim}")

            if result.used_images:
                with st.expander("🖼️ Ảnh trang scan gốc đã đọc"):
                    img_cols = st.columns(len(result.used_images))
                    for col, img_file in zip(img_cols, result.used_images):
                        if Path(img_file).is_file():
                            col.image(img_file, caption=Path(img_file).name, use_container_width=True)

            with st.expander(f"📚 Đoạn trích đã truy xuất ({len(result.retrieved)})"):
                for chunk in result.retrieved:
                    st.markdown(
                        f"**Trang {chunk.page}** — `{chunk.heading_prefix}` "
                        f"(RRF `{chunk.rrf_score:.4f}`"
                        + (f", Rerank `{chunk.rerank_score:.3f}`" if chunk.rerank_score is not None else "")
                        + ")"
                    )
                    st.text(chunk.parent_text[:1500])
