from __future__ import annotations

import json
import tempfile
import time
import unittest
from pathlib import Path

import numpy as np

from src.calibration import (
    CalibrationParams,
    compute_ece,
    fit_conformal_quantile,
    fit_temperature_choice,
    predict_conformal_set,
    scale_choice_probs,
    softmax_with_temperature,
)
from src.chunking import parse_page_markdown
from src.config import load_config
from src.engine.base import BaseDecisionEngine, BaseReasoner
from src.engine.prompts import extract_json_object, extract_python_code
from src.pipeline import DualProcessRAGPipeline
from src.retrieval import FormulaRegistry, HybridKnowledgeIndex
from src.sandbox import match_numeric_option, run_math_sandbox
from src.schemas import JudgeVerdict, QuestionInput, RetrievedChunk, RouteDecision, System1Decision
from src.text_utils import (
    build_fts_query,
    detect_visual_heuristic,
    expand_with_glossary,
    fold_vietnamese,
    load_glossary,
    parse_mcq_text,
    tokenize_for_fts,
)

REPO_ROOT = Path(__file__).resolve().parent.parent


class CalibrationTests(unittest.TestCase):
    def test_temperature_scaling_matches_worked_example(self):
        logits = [3.0, 1.0, 0.0, -1.0]
        p_t1 = softmax_with_temperature(logits, temperature=1.0)
        p_t2 = softmax_with_temperature(logits, temperature=2.0)
        self.assertAlmostEqual(p_t1[0], 0.831, places=2)
        self.assertAlmostEqual(p_t2[0], 0.579, places=2)
        self.assertAlmostEqual(sum(p_t2), 1.0, places=6)

    def test_fit_temperature_reduces_overconfidence_and_ece(self):
        # Deliberately overconfident logits: confident ~95% but only 60% accurate.
        logits_list = [[3.5, 0.0, 0.0, 0.0]] * 10
        labels = [0] * 6 + [1, 2, 3, 1]
        ece_before = compute_ece([softmax_with_temperature(z, 1.0)[0] for z in logits_list], [int(y == 0) for y in labels])
        t_opt = fit_temperature_choice(logits_list, labels)
        self.assertGreater(t_opt, 1.5)
        ece_after = compute_ece([softmax_with_temperature(z, t_opt)[0] for z in logits_list], [int(y == 0) for y in labels])
        self.assertLess(ece_after, ece_before)

    def test_split_conformal_set_always_nonempty_and_preserves_coverage(self):
        probs_list = [
            {"A": 0.90, "B": 0.05, "C": 0.03, "D": 0.02},
            {"A": 0.55, "B": 0.35, "C": 0.06, "D": 0.04},
            {"A": 0.42, "B": 0.40, "C": 0.10, "D": 0.08},
            {"A": 0.80, "B": 0.10, "C": 0.05, "D": 0.05},
        ]
        q_hat = fit_conformal_quantile(probs_list, ["A", "A", "B", "A"], alpha=0.05)
        cset_easy = predict_conformal_set({"A": 0.97, "B": 0.01, "C": 0.01, "D": 0.01}, q_hat)
        cset_hard = predict_conformal_set({"A": 0.45, "B": 0.43, "C": 0.07, "D": 0.05}, q_hat)
        self.assertEqual(cset_easy, ["A"])
        self.assertEqual(set(cset_hard), {"A", "B"})

    def test_calibration_roundtrip_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "cal.json"
            src = CalibrationParams(choice_temperature=1.85, conformal_q_hat=0.62, val_ece_after=0.024)
            src.save(p)
            loaded = CalibrationParams.load(p)
            self.assertEqual(loaded.choice_temperature, 1.85)
            self.assertEqual(loaded.conformal_q_hat, 0.62)


class SandboxTests(unittest.TestCase):
    def test_modbus_rtu_t35_calculation_and_matching(self):
        code = (
            "import math\n"
            "baud_rate = 9600\n"
            "bits_per_char = 11\n"
            "t_35_sec = 3.5 * bits_per_char / baud_rate\n"
            "result = t_35_sec * 1000\n"
            "unit = 'ms'\n"
        )
        options = {"A": "2.92 ms", "B": "3.65 ms", "C": "4.01 ms", "D": "1.75 ms"}
        out = run_math_sandbox(code, options=options, timeout_seconds=3.0)
        self.assertTrue(out.ok, out.error)
        self.assertAlmostEqual(out.value or 0.0, 4.0104, places=3)
        self.assertEqual(out.matched_option, "C")

    def test_unit_conversion_matching_us_to_ms(self):
        matched, _ = match_numeric_option(4010.4, "us", {"A": "2.92 ms", "B": "4.01 ms"})
        self.assertEqual(matched, "B")

    def test_security_blocks_imports_dunders_and_huge_pow(self):
        for bad in (
            "import os\nresult = 1",
            "x = open('secret.txt')",
            "x = ().__class__.__mro__",
            "while True:\n    pass",
            "result = __import__('sys')",
        ):
            out = run_math_sandbox(bad)
            self.assertFalse(out.ok, f"Should reject: {bad}")
            self.assertIn("SecurityError", out.error or "")

        dos = run_math_sandbox("result = 10 ** 10000", timeout_seconds=2.0)
        self.assertFalse(dos.ok)


class TextAndChunkingTests(unittest.TestCase):
    def test_vietnamese_folding_and_fts_hyphen_preservation(self):
        self.assertEqual(fold_vietnamese("Đường thẳng cáp xoắn cặp"), "Duong thang cap xoan cap")
        tokens = tokenize_for_fts("Chuẩn 10BASE-T và RS-485 dùng CSMA/CD")
        self.assertIn("10base_t", tokens)
        self.assertIn("rs_485", tokens)
        self.assertIn("csma_cd", tokens)
        query = build_fts_query("Chuẩn 10BASE-T dùng cáp xoắn cặp?")
        self.assertIn('"10base_t"', query)

    def test_parse_inline_and_multiline_mcq(self):
        raw_inline = "Chuẩn nào hình sao? a) 10BASE-T b) 10BASE2 c) 10BASE5 d) Token Ring"
        q = parse_mcq_text(raw_inline)
        self.assertEqual(set(q.options.keys()), {"A", "B", "C", "D"})
        self.assertEqual(q.options["A"], "10BASE-T")

        raw_multi = "Câu hỏi?\nA. Đúng\nB. Sai"
        q2 = parse_mcq_text(raw_multi)
        self.assertEqual(q2.options, {"A": "Đúng", "B": "Sai"})

    def test_glossary_expansion(self):
        glossary = load_glossary(REPO_ROOT / "data" / "corpus" / "glossary.json")
        expanded = expand_with_glossary("cáp xoắn cặp hình sao", glossary)
        self.assertIn("twisted pair", expanded.lower())

    def test_visual_heuristic_ignores_star_topology_matches_figure_ref(self):
        self.assertFalse(detect_visual_heuristic("Chuẩn mạng nào dùng cấu trúc mạng hình sao và cáp xoắn cặp?"))
        self.assertTrue(detect_visual_heuristic("Theo Hình 4.28, trường FCS dài bao nhiêu byte?"))
        self.assertTrue(detect_visual_heuristic("Dựa vào sơ đồ cấu trúc khung PROFIBUS-DP..."))

    def test_parent_child_chunker_never_splits_markdown_table(self):
        md = (
            "# Chương 4: Các hệ thống bus tiêu biểu\n"
            "## 4.6. Industrial Ethernet\n"
            "Chuẩn 10BASE-T dùng cáp xoắn cặp.\n\n"
            "### Bảng 4.12 [TABLE:ch4_t12 | img:tbl_4_12.png]\n"
            "| Chuẩn | Tốc độ | Cáp | Cấu trúc |\n"
            "| :--- | :--- | :--- | :--- |\n"
            "| 10BASE-T | 10 Mbps | Xoắn cặp | Hình sao |\n"
            "| 10BASE2 | 10 Mbps | Đồng trục mảnh | Bus |\n"
            "| 10BASE5 | 10 Mbps | Đồng trục dày | Bus |\n"
        )
        parents, children, ch, sec = parse_page_markdown(
            md,
            source="book.pdf",
            page=142,
            child_max_tokens=30,  # Intentionally tiny to prove table stays whole!
            default_page_image="page_142.png",
        )
        self.assertEqual(ch, "Chương 4: Các hệ thống bus tiêu biểu")
        self.assertEqual(sec, "4.6. Industrial Ethernet")
        self.assertEqual(len(parents), 1)
        table_children = [c for c in children if c.chunk_kind == "table"]
        self.assertEqual(len(table_children), 1)
        self.assertIn("10BASE-T", table_children[0].text)
        self.assertIn("10BASE5", table_children[0].text)
        self.assertIn("tbl_4_12.png", table_children[0].image_refs)


class RetrievalTests(unittest.TestCase):
    def test_hybrid_rrf_beats_dense_only_for_exact_standard_code(self):
        with tempfile.TemporaryDirectory() as tmp:
            idx = HybridKnowledgeIndex(tmp)
            p1, c1, _, _ = parse_page_markdown(
                "# Chương 4\n## 4.6 Ethernet\n10BASE-T dùng cấu trúc hình sao và cáp xoắn cặp UTP.",
                source="book.pdf",
                page=142,
            )
            p2, c2, _, _ = parse_page_markdown(
                "# Chương 2\n## 2.2 Môi trường truyền\nGiới thiệu chung về cáp xoắn cặp UTP/STP.",
                source="book.pdf",
                page=48,
            )
            p3, c3, _, _ = parse_page_markdown(
                "# Chương 4\n## 4.5 Ethernet cơ sở\n10BASE-T là chuẩn hình sao phổ biến.",
                source="book.pdf",
                page=140,
            )
            parents = p1 + p2 + p3
            children = c1 + c2 + c3
            # Give generic page 48 higher dense vector similarity than page 142; BM25 pushes 142 above 48.
            dense = np.array([[0.85, 0.52], [0.99, 0.14], [0.50, 0.86]], dtype=np.float32)
            idx.build(parents, children, dense_vectors=dense)

            class FakeEmbedder:
                def embed_dense(self, texts):
                    return np.array([[1.0, 0.0] for _ in texts], dtype=np.float32)

                def embed_sparse(self, texts):
                    return None

            hits = idx.search("10BASE-T cấu trúc hình sao cáp xoắn cặp", embedder=FakeEmbedder(), max_parents=2)
            self.assertEqual(hits[0].page, 142)

    def test_formula_registry_finds_modbus_rtu(self):
        reg = FormulaRegistry.load(REPO_ROOT / "data" / "corpus" / "formula_registry.json")
        hits = reg.search("Modbus RTU khoảng lặng 3.5 ký tự 9600 bps")
        self.assertTrue(hits)
        self.assertEqual(hits[0].id, "modbus_rtu_t35")


class _ScriptedEngine(BaseDecisionEngine, BaseReasoner):
    """Deterministic fake engine to test all 4 Dual-Process branches + watchdog."""

    def __init__(
        self,
        *,
        route: RouteDecision,
        s1_calls: list[System1Decision],
        gen_outputs: list[str],
        judge_calls: list[JudgeVerdict],
        gen_delay: float = 0.0,
    ):
        self._route = route
        self._s1_calls = list(s1_calls)
        self._gen_outputs = list(gen_outputs)
        self._judge_calls = list(judge_calls)
        self._gen_delay = gen_delay
        self.gen_count = 0
        self.images_seen_by_s2: list[list[str]] = []

    def route_question(self, q):
        return self._route

    def score_options(self, q, route, evidence, *, image_paths=()):
        return self._s1_calls.pop(0) if len(self._s1_calls) > 1 else self._s1_calls[0]

    def judge_claims(self, q, route, candidate_answers, claims, evidence, *, image_paths=(), reject_threshold=0.4):
        return self._judge_calls.pop(0) if len(self._judge_calls) > 1 else self._judge_calls[0]

    def generate_text(self, system_prompt, user_prompt, *, image_paths=(), temperature=0.0, max_new_tokens=640):
        self.gen_count += 1
        self.images_seen_by_s2.append(list(image_paths))
        if self._gen_delay > 0:
            time.sleep(self._gen_delay)
        return self._gen_outputs.pop(0) if len(self._gen_outputs) > 1 else self._gen_outputs[0]


class PipelineEndToEndTests(unittest.TestCase):
    def _make_index(self, tmpdir: Path) -> HybridKnowledgeIndex:
        idx = HybridKnowledgeIndex(tmpdir / "idx")
        pages = [
            (142, "# Chương 4\n## 4.6 Ethernet\nChuẩn 10BASE-T dùng cấu trúc hình sao và cáp xoắn cặp."),
            (118, "# Chương 4\n## 4.3 Modbus\nModbus RTU khoảng lặng 3.5 ký tự, khung 11 bit ở 9600 bps."),
            (35, "# Chương 2\n## 2.3 RS-485\nRS-485 truyền tín hiệu vi sai, 32 trạm/segment, half-duplex 2 dây, trở đầu cuối 120 ohm."),
            (165, "# Chương 4\n## 4.4 AS-i\nAS-i dùng Master-Slave hỏi vòng, chu kỳ tối đa 5 ms cho 31 slave, cấp nguồn 2 dây."),
        ]
        all_p, all_c = [], []
        img_dir = tmpdir / "images"
        img_dir.mkdir(parents=True, exist_ok=True)
        for pnum, text in pages:
            (img_dir / f"page_{pnum:03d}.png").write_bytes(b"fake-png")
            ps, cs, _, _ = parse_page_markdown(text, source="book.pdf", page=pnum, default_page_image=f"page_{pnum:03d}.png")
            all_p.extend(ps)
            all_c.extend(cs)
        idx.build(all_p, all_c)
        return idx

    def test_example_a_single_choice_fast_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            cfg = load_config("dev_local", root=REPO_ROOT)
            cfg.paths.page_images_dir = tpath / "images"
            idx = self._make_index(tpath)
            eng = _ScriptedEngine(
                route=RouteDecision(q_type="FACTUAL", q_format="SINGLE", has_negation=False),
                s1_calls=[
                    System1Decision(
                        option_probs={"A": 0.964, "B": 0.016, "C": 0.012, "D": 0.008},
                        selected=["A"],
                        conformal_set=["A"],
                        abstain=False,
                        unbound=False,
                    )
                ],
                gen_outputs=[],
                judge_calls=[],
            )
            pipe = DualProcessRAGPipeline(cfg, idx, eng, eng)
            q = QuestionInput(
                question_id="exA",
                question="Chuẩn mạng nào dùng hình sao và cáp xoắn cặp?",
                options={"A": "10BASE-T", "B": "10BASE2", "C": "10BASE5", "D": "Token Ring"},
            )
            res = pipe.answer(q, mode="fast")
            self.assertEqual(res.answers, ["A"])
            self.assertEqual(res.path_taken, "fast_path")
            self.assertEqual(eng.gen_count, 0)

    def test_example_b_calculation_pot_overrides_llm_guess(self):
        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            cfg = load_config("dev_local", root=REPO_ROOT)
            cfg.paths.page_images_dir = tpath / "images"
            idx = self._make_index(tpath)
            # LLM guesses "A" in JSON but writes accurate Python yielding 4.01 ms ("C") -> Sandbox wins!
            pot_json = json.dumps(
                {
                    "formula_used": "t_35 = 3.5 * 11 / 9600",
                    "assumptions": ["11 bit/ký tự ở 9600 bps <= 19200 bps"],
                    "python_code": "result = 3.5 * 11 / 9600 * 1000\nunit = 'ms'",
                    "answers": ["A"],
                    "reasoning": "Áp dụng công thức Modbus RTU.",
                    "cited_pages": [118],
                },
                ensure_ascii=False,
            )
            eng = _ScriptedEngine(
                route=RouteDecision(q_type="CALCULATION", q_format="SINGLE", has_negation=False),
                s1_calls=[
                    System1Decision(
                        option_probs={"A": 0.30, "B": 0.25, "C": 0.25, "D": 0.20},
                        selected=["A"],
                        conformal_set=["A", "B", "C"],
                    )
                ],
                gen_outputs=[pot_json],
                judge_calls=[
                    JudgeVerdict(
                        supported_prob=0.96,
                        option_support={"A": 0.1, "B": 0.1, "C": 0.96, "D": 0.1},
                        claim_scores=[("11 bit/ký tự", 0.98)],
                        rejected=False,
                    )
                ],
            )
            pipe = DualProcessRAGPipeline(cfg, idx, eng, eng)
            q = QuestionInput(
                question_id="exB",
                question="Modbus RTU 11 bit ở 9600 bps, khoảng lặng 3.5 ký tự là bao nhiêu?",
                options={"A": "2.92 ms", "B": "3.65 ms", "C": "4.01 ms", "D": "1.75 ms"},
            )
            res = pipe.answer(q, mode="fast")  # Must NOT fast-path calculation!
            self.assertEqual(res.answers, ["C"])
            self.assertEqual(res.path_taken, "system2_calc")
            self.assertIsNotNone(res.system2.sandbox)
            self.assertEqual(res.system2.sandbox.matched_option, "C")

    def test_example_c_multi_select_independent_bool(self):
        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            cfg = load_config("dev_local", root=REPO_ROOT)
            cfg.pipeline.self_consistency_k = 1
            idx = self._make_index(tpath)
            s2_json = json.dumps(
                {
                    "option_verdicts": {"A": True, "B": False, "C": True, "D": True},
                    "answers": ["A", "C", "D"],
                    "reasoning": "RS-485 hỗ trợ 32 trạm/đoạn nên B sai.",
                    "claims": ["RS-485 dùng tín hiệu vi sai"],
                    "cited_pages": [35],
                },
                ensure_ascii=False,
            )
            eng = _ScriptedEngine(
                route=RouteDecision(q_type="FACTUAL", q_format="MULTI", has_negation=False),
                s1_calls=[
                    System1Decision(
                        option_probs={"A": 0.94, "B": 0.06, "C": 0.89, "D": 0.91},
                        selected=["A", "C", "D"],
                        conformal_set=["A", "C", "D"],
                        mode="bool",
                    )
                ],
                gen_outputs=[s2_json],
                judge_calls=[
                    JudgeVerdict(
                        supported_prob=0.94,
                        option_support={"A": 0.96, "B": 0.05, "C": 0.92, "D": 0.94},
                        rejected=False,
                    )
                ],
            )
            pipe = DualProcessRAGPipeline(cfg, idx, eng, eng)
            q = QuestionInput(
                question_id="exC",
                question="Những đặc điểm nào ĐÚNG với RS-485?",
                options={"A": "Vi sai", "B": "Tối đa 2 trạm", "C": "Half-duplex", "D": "Trở đầu cuối"},
            )
            res = pipe.answer(q, mode="accuracy")
            self.assertEqual(res.answers, ["A", "C", "D"])
            self.assertAlmostEqual(res.fused_scores["A"], 0.975, places=3)

    def test_example_d_negation_judge_critique_triggers_visual_escalation(self):
        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            cfg = load_config("dev_local", root=REPO_ROOT)
            cfg.paths.page_images_dir = tpath / "images"
            cfg.pipeline.enable_visual_escalation = True
            cfg.pipeline.self_consistency_k = 1
            idx = self._make_index(tpath)
            wrong_s2 = json.dumps(
                {
                    "answers": ["B"],
                    "reasoning": "AS-i dùng token passing.",
                    "claims": ["AS-i dùng token passing"],
                    "cited_pages": [165],
                },
                ensure_ascii=False,
            )
            fixed_s2 = json.dumps(
                {
                    "answers": ["D"],
                    "reasoning": "AS-i là bus Master-Slave cấp bit, không truyền video 100 Mbps.",
                    "claims": ["AS-i là bus Master-Slave"],
                    "cited_pages": [165],
                },
                ensure_ascii=False,
            )
            eng = _ScriptedEngine(
                route=RouteDecision(q_type="FACTUAL", q_format="SINGLE", has_negation=True),
                s1_calls=[
                    System1Decision(
                        option_probs={"A": 0.05, "B": 0.12, "C": 0.05, "D": 0.78},
                        selected=["D"],
                        conformal_set=["D", "B"],
                    )
                ],
                gen_outputs=[wrong_s2, fixed_s2],
                judge_calls=[
                    JudgeVerdict(
                        supported_prob=0.14,
                        option_support={"A": 0.1, "B": 0.14, "C": 0.1, "D": 0.85},
                        claim_scores=[("AS-i dùng token passing", 0.14)],
                        rejected=True,
                    ),
                    JudgeVerdict(
                        supported_prob=0.91,
                        option_support={"A": 0.05, "B": 0.05, "C": 0.05, "D": 0.91},
                        claim_scores=[("AS-i là bus Master-Slave", 0.91)],
                        rejected=False,
                    ),
                ],
            )
            pipe = DualProcessRAGPipeline(cfg, idx, eng, eng)
            q = QuestionInput(
                question_id="exD",
                question="Phát biểu nào KHÔNG ĐÚNG về AS-i?",
                options={"A": "Cáp 2 dây", "B": "Master-Slave", "C": "5 ms", "D": "Video 100 Mbps"},
            )
            res = pipe.answer(q, mode="accuracy")
            self.assertTrue(res.critique_triggered)
            self.assertEqual(res.answers, ["D"])
            self.assertTrue(any("page_165.png" in p for p in eng.images_seen_by_s2[-1]))

    def test_watchdog_returns_system1_backup_without_blocking(self):
        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            cfg = load_config("dev_local", root=REPO_ROOT)
            cfg.pipeline.watchdog_seconds = 0.25
            idx = self._make_index(tpath)
            eng = _ScriptedEngine(
                route=RouteDecision(q_type="FACTUAL", q_format="SINGLE", has_negation=False),
                s1_calls=[
                    System1Decision(
                        option_probs={"A": 0.82, "B": 0.10, "C": 0.05, "D": 0.03},
                        selected=["A"],
                        conformal_set=["A", "B"],
                    )
                ],
                gen_outputs=['{"answers": ["B"]}'],
                judge_calls=[],
                gen_delay=2.0,  # Much longer than watchdog 0.25s!
            )
            pipe = DualProcessRAGPipeline(cfg, idx, eng, eng)
            q = QuestionInput(
                question_id="wd",
                question="Chuẩn nào hình sao?",
                options={"A": "10BASE-T", "B": "10BASE2"},
            )
            t0 = time.perf_counter()
            res = pipe.answer(q, mode="accuracy")
            elapsed = time.perf_counter() - t0
            self.assertEqual(res.path_taken, "watchdog_fallback")
            self.assertEqual(res.answers, ["A"])
            self.assertLess(elapsed, 1.0)


class PromptExtractionTests(unittest.TestCase):
    def test_extract_json_and_python_fences(self):
        raw = 'Giải thích:\n```json\n{"answers": ["C"], "python_code": "result = 2 + 2"}\n```'
        parsed = extract_json_object(raw)
        self.assertEqual(parsed["answers"], ["C"])
        self.assertEqual(extract_python_code(raw, parsed), "result = 2 + 2")


if __name__ == "__main__":
    unittest.main()
