from __future__ import annotations

import time
from concurrent.futures import ThreadPoolExecutor, TimeoutError as FuturesTimeoutError
from pathlib import Path
from typing import Any, Mapping, Sequence

from src.calibration import CalibrationParams
from src.config import AppConfig
from src.engine.base import BaseDecisionEngine, BaseReasoner
from src.engine.mock import MockDualEngine
from src.engine.prompts import (
    SYSTEM_PROMPT_VI,
    build_critique_prompt,
    build_pot_calculation_prompt,
    build_reasoning_prompt,
    extract_json_object,
    extract_python_code,
    parse_answer_letters,
)
from src.engine.unified_qwen_vega import UnifiedQwenVegaEngine
from src.retrieval import BGEM3Embedder, BGEReranker, Embedder, FormulaRegistry, HybridKnowledgeIndex, Reranker
from src.sandbox import run_math_sandbox
from src.schemas import (
    FinalAnswer,
    FormulaEntry,
    JudgeVerdict,
    QuestionInput,
    RetrievedChunk,
    RouteDecision,
    SandboxOutcome,
    System1Decision,
    System2Result,
)
from src.text_utils import load_glossary, normalize_technical_text


class DualProcessRAGPipeline:
    """Orchestrates System 1 (Laya 0.5 vega-U) + System 2 (Qwen3.5-4B Multimodal) + Python Sandbox."""

    def __init__(
        self,
        config: AppConfig,
        index: HybridKnowledgeIndex,
        decision_engine: BaseDecisionEngine,
        reasoner: BaseReasoner,
        *,
        embedder: Embedder | None = None,
        reranker: Reranker | None = None,
        glossary: Mapping[str, Any] | None = None,
        formula_registry: FormulaRegistry | None = None,
    ):
        self.config = config
        self.index = index
        self.decision_engine = decision_engine
        self.reasoner = reasoner
        self.embedder = embedder
        self.reranker = reranker
        self.glossary = glossary if glossary is not None else load_glossary(config.paths.glossary_path)
        self.formula_registry = (
            formula_registry
            if formula_registry is not None
            else FormulaRegistry.load(config.paths.formula_registry_path)
        )

    def _resolve_images(
        self,
        evidence: Sequence[RetrievedChunk],
        q: QuestionInput,
        *,
        force_pages: bool = False,
    ) -> list[str]:
        if not self.config.pipeline.enable_visual_escalation and not q.image_paths:
            return []
        found: list[str] = []
        seen: set[str] = set()

        def _add(candidate: Path) -> None:
            resolved = str(candidate)
            if candidate.is_file() and resolved not in seen:
                seen.add(resolved)
                found.append(resolved)

        for raw in q.image_paths:
            _add(Path(raw))

        crops_dir = self.config.paths.page_crops_dir
        full_dir = self.config.paths.page_images_dir
        limit = self.config.engine.max_images_per_call

        for chunk in evidence:
            if not force_pages and not (chunk.has_table or chunk.has_figure):
                continue
            for ref in chunk.image_refs:
                ref_path = Path(ref)
                if ref_path.is_absolute():
                    _add(ref_path)
                else:
                    _add(crops_dir / ref)
                    _add(full_dir / ref)
            _add(full_dir / f"page_{chunk.page:03d}.png")
            if len(found) >= limit:
                break

        return found[:limit]

    def _can_fast_path(self, route: RouteDecision, s1: System1Decision, mode: str) -> bool:
        if mode != "fast":
            return False
        if route.q_type != "FACTUAL" or route.q_format != "SINGLE" or route.has_negation:
            return False
        if s1.abstain or s1.unbound:
            return False
        if len(s1.conformal_set) != 1:
            return False
        return (
            s1.top_prob >= self.config.pipeline.fast_path_min_prob
            and s1.margin >= self.config.pipeline.fast_path_min_margin
        )

    def _run_calculation_system2(
        self,
        q: QuestionInput,
        evidence: Sequence[RetrievedChunk],
        formulas: Sequence[FormulaEntry],
        images: Sequence[str],
    ) -> System2Result:
        start = time.perf_counter()
        opts = q.normalized_options()
        keys = list(opts.keys())
        prompt = build_pot_calculation_prompt(
            q, evidence, formulas, used_images=images, max_total_chars=self.config.engine.s2_max_context_chars
        )

        raw = self.reasoner.generate_text(
            SYSTEM_PROMPT_VI,
            prompt,
            image_paths=images,
            temperature=0.0,
            max_new_tokens=self.config.engine.max_new_tokens,
        )
        parsed = extract_json_object(raw)
        code = extract_python_code(raw, parsed)
        sandbox: SandboxOutcome | None = None

        if code:
            sandbox = run_math_sandbox(
                code,
                options=opts,
                timeout_seconds=self.config.pipeline.sandbox_timeout_seconds,
            )
            # Single self-repair pass if Python snippet failed to compile/execute.
            if not sandbox.ok:
                repair_prompt = (
                    f"{prompt}\n\nMã Python trước đó bị lỗi:\n```python\n{code}\n```\n"
                    f"Lỗi: {sandbox.error}\nHãy sửa lại mã Python an toàn (không import os/sys) và trả JSON."
                )
                raw_retry = self.reasoner.generate_text(
                    SYSTEM_PROMPT_VI,
                    repair_prompt,
                    image_paths=images,
                    temperature=0.0,
                    max_new_tokens=self.config.engine.max_new_tokens,
                )
                parsed_retry = extract_json_object(raw_retry)
                code_retry = extract_python_code(raw_retry, parsed_retry)
                if code_retry:
                    sandbox_retry = run_math_sandbox(
                        code_retry,
                        options=opts,
                        timeout_seconds=self.config.pipeline.sandbox_timeout_seconds,
                    )
                    if sandbox_retry.ok:
                        raw, parsed, code, sandbox = raw_retry, parsed_retry, code_retry, sandbox_retry

        llm_answers = parse_answer_letters(parsed.get("answers"), keys, fallback_text=raw)
        votes = {k: 0.0 for k in keys}
        if sandbox and sandbox.ok and sandbox.matched_option in votes:
            selected = [sandbox.matched_option]
            votes[sandbox.matched_option] = 1.0
        elif llm_answers:
            selected = [llm_answers[0]]
            votes[llm_answers[0]] = 1.0
        else:
            selected = []

        assumptions = parsed.get("assumptions")
        claims: list[str] = []
        if isinstance(parsed.get("formula_used"), str) and parsed["formula_used"].strip():
            claims.append(f"Công thức sử dụng: {parsed['formula_used'].strip()}")
        if isinstance(assumptions, list):
            claims.extend(str(a).strip() for a in assumptions if str(a).strip())

        reasoning = str(parsed.get("reasoning", "")).strip() or raw[:800]
        if sandbox and sandbox.ok and sandbox.value is not None:
            unit_str = f" {sandbox.unit}" if sandbox.unit else ""
            match_str = f" -> khớp phương án {sandbox.matched_option}" if sandbox.matched_option else ""
            reasoning = f"{reasoning}\n[Python Sandbox] result = {sandbox.value:g}{unit_str}{match_str}".strip()

        cited = [int(p) for p in parsed.get("cited_pages", []) if isinstance(p, (int, float))]
        return System2Result(
            selected=selected,
            option_votes=votes,
            reasoning=reasoning,
            cited_pages=list(dict.fromkeys(cited)),
            claims=claims,
            python_code=code,
            sandbox=sandbox,
            used_images=list(images),
            samples=[parsed or {"raw": raw}],
            latency_ms=(time.perf_counter() - start) * 1000.0,
        )

    def _run_reasoning_system2(
        self,
        q: QuestionInput,
        route: RouteDecision,
        evidence: Sequence[RetrievedChunk],
        conformal_set: Sequence[str],
        images: Sequence[str],
        t0: float,
    ) -> System2Result:
        start = time.perf_counter()
        opts = q.normalized_options()
        keys = list(opts.keys())
        prompt = build_reasoning_prompt(
            q,
            route,
            evidence,
            conformal_set=conformal_set,
            used_images=images,
            max_total_chars=self.config.engine.s2_max_context_chars,
        )

        k_target = max(1, int(self.config.pipeline.self_consistency_k))
        samples: list[dict[str, Any]] = []
        sample_answers: list[list[str]] = []

        def _draw(temp: float) -> tuple[dict[str, Any], list[str], str]:
            raw = self.reasoner.generate_text(
                SYSTEM_PROMPT_VI,
                prompt,
                image_paths=images,
                temperature=temp,
                max_new_tokens=self.config.engine.max_new_tokens,
            )
            parsed = extract_json_object(raw)
            ans = parse_answer_letters(parsed.get("answers"), keys, fallback_text=raw)

            # Safeguard 1: For negation single-choice, cross-check `option_is_true_in_book`.
            if route.has_negation and route.q_format == "SINGLE":
                truth_map = parsed.get("option_is_true_in_book")
                if isinstance(truth_map, dict):
                    false_opts = [
                        str(k).upper()
                        for k, v in truth_map.items()
                        if v is False and str(k).upper() in opts
                    ]
                    if len(false_opts) == 1:
                        ans = false_opts

            # Safeguard 2: For multi-select, read `option_verdicts` if `answers` is empty.
            if route.q_format == "MULTI":
                verdicts = parsed.get("option_verdicts")
                if isinstance(verdicts, dict) and not ans:
                    ans = [
                        str(k).upper()
                        for k, v in verdicts.items()
                        if v is True and str(k).upper() in opts
                    ]
            return parsed, ans, raw

        # Sample 1: greedy deterministic.
        p1, a1, r1 = _draw(0.0)
        samples.append(p1 or {"raw": r1})
        sample_answers.append(a1)

        # Sample 2..k: low-temperature self-consistency (only while comfortably under watchdog).
        for _ in range(1, k_target):
            if (time.perf_counter() - t0) >= self.config.pipeline.watchdog_seconds * 0.60:
                break
            pk, ak, rk = _draw(self.config.engine.temperature_sc)
            samples.append(pk or {"raw": rk})
            sample_answers.append(ak)

        # Automatic tie-breaker sample if first 2 disagree and budget permits.
        if (
            len(sample_answers) == 2
            and set(sample_answers[0]) != set(sample_answers[1])
            and (time.perf_counter() - t0) < self.config.pipeline.watchdog_seconds * 0.65
        ):
            p3, a3, r3 = _draw(self.config.engine.temperature_sc)
            samples.append(p3 or {"raw": r3})
            sample_answers.append(a3)

        n_samples = max(1, len(sample_answers))
        votes = {k: 0.0 for k in keys}
        for ans_list in sample_answers:
            for letter in ans_list:
                if letter in votes:
                    votes[letter] += 1.0 / n_samples

        if route.q_format == "MULTI":
            selected = [k for k in keys if votes[k] >= 0.5]
            if not selected and keys and max(votes.values()) > 0:
                selected = [max(votes.items(), key=lambda kv: kv[1])[0]]
        else:
            best = max(votes.items(), key=lambda kv: kv[1])[0] if keys and max(votes.values()) > 0 else ""
            selected = [best] if best else []

        # Pick reasoning & claims from the first sample agreeing with `selected`.
        chosen_sample = samples[0]
        for smp, ans_list in zip(samples, sample_answers):
            if set(ans_list) == set(selected):
                chosen_sample = smp
                break

        reasoning = str(chosen_sample.get("reasoning", "")).strip() or str(chosen_sample.get("raw", ""))[:800]
        raw_claims = chosen_sample.get("claims", [])
        claims = [str(c).strip() for c in raw_claims if str(c).strip()] if isinstance(raw_claims, list) else []
        if not claims and reasoning:
            claims = [reasoning[:320]]
        cited = [int(p) for p in chosen_sample.get("cited_pages", []) if isinstance(p, (int, float))]

        return System2Result(
            selected=selected,
            option_votes={k: round(v, 4) for k, v in votes.items()},
            reasoning=reasoning,
            cited_pages=list(dict.fromkeys(cited)),
            claims=claims,
            used_images=list(images),
            samples=samples,
            latency_ms=(time.perf_counter() - start) * 1000.0,
        )

    def _fuse_decisions(
        self,
        keys: Sequence[str],
        route: RouteDecision,
        s1: System1Decision,
        s2: System2Result,
        judge: JudgeVerdict,
    ) -> tuple[list[str], dict[str, float], float]:
        w = self.config.pipeline.fusion_weights
        fused: dict[str, float] = {}

        if route.q_type == "CALCULATION" and s2.sandbox and s2.sandbox.ok and s2.sandbox.matched_option in keys:
            # Deterministic Python arithmetic dominates over System 1 on calculation questions.
            matched = s2.sandbox.matched_option
            for k in keys:
                calc_term = 1.0 if k == matched else 0.0
                fused[k] = round(0.75 * calc_term + 0.15 * judge.option_support.get(k, 0.5) + 0.10 * s1.option_probs.get(k, 0.0), 4)
            return [matched], fused, round(min(0.99, 0.70 + 0.29 * judge.supported_prob), 4)

        w_sum = max(1e-6, w.system1 + w.system2 + w.judge)
        for k in keys:
            score = (
                w.system1 * s1.option_probs.get(k, 0.0)
                + w.system2 * s2.option_votes.get(k, 0.0)
                + w.judge * judge.option_support.get(k, 0.5)
            ) / w_sum
            fused[k] = round(score, 4)

        if route.q_format == "MULTI":
            thresh = self.config.pipeline.multi_select_threshold
            selected = [k for k in keys if fused[k] >= thresh]
            if not selected and keys:
                selected = [max(fused.items(), key=lambda kv: kv[1])[0]]
            conf = sum(fused[k] for k in selected) / max(1, len(selected))
            return selected, fused, round(conf, 4)

        best = max(fused.items(), key=lambda kv: kv[1])[0] if keys else ""
        return ([best] if best else []), fused, round(fused.get(best, 0.0), 4)

    def answer(self, q: QuestionInput, *, mode: str | None = None) -> FinalAnswer:
        t0 = time.perf_counter()
        active_mode = mode or self.config.pipeline.mode
        opts = q.normalized_options()
        keys = list(opts.keys())
        clean_q = QuestionInput(
            question=normalize_technical_text(q.question, self.glossary),
            options={k: normalize_technical_text(v, self.glossary) for k, v in opts.items()},
            question_id=q.question_id,
            format_hint=q.format_hint,
            image_paths=list(q.image_paths),
        )

        # Step 1–2: System 1 Query Router (Laya 0.5 / vega-U).
        route = self.decision_engine.route_question(clean_q)
        print(
            f"[pipeline t={time.perf_counter() - t0:.2f}s] Router -> type={route.q_type} fmt={route.q_format} neg={route.has_negation}",
            flush=True,
        )

        # Step 3–4: Hybrid Retrieval (+ Formula Registry if CALCULATION).
        rcfg = self.config.retrieval
        query_with_opts = f"{clean_q.question} " + " ".join(clean_q.options.values())
        if route.q_format == "MULTI":
            evidence = self.index.search_per_option(
                clean_q.question,
                clean_q.options,
                embedder=self.embedder,
                reranker=self.reranker if rcfg.use_reranker else None,
                glossary=self.glossary,
                total_max_parents=max(rcfg.max_parents, 6),
            )
        else:
            evidence = self.index.search(
                query_with_opts,
                embedder=self.embedder,
                reranker=self.reranker if rcfg.use_reranker else None,
                glossary=self.glossary,
                rrf_k=rcfg.rrf_k,
                sparse_top_k=rcfg.sparse_top_k,
                dense_top_k=rcfg.dense_top_k,
                fused_top_k=rcfg.fused_top_k,
                rerank_top_k=rcfg.rerank_top_k,
                max_parents=rcfg.max_parents,
            )

        formulas: list[FormulaEntry] = []
        if route.q_type == "CALCULATION":
            formulas = self.formula_registry.search(query_with_opts, top_k=3)

        # Decide whether to attach scanned page images right away.
        initial_images = self._resolve_images(evidence, clean_q, force_pages=route.needs_visual)

        # Step 5: System 1 Scorer (Laya 0.5) -> immediate anytime backup answer!
        s1 = self.decision_engine.score_options(clean_q, route, evidence, image_paths=initial_images)
        print(
            f"[pipeline t={time.perf_counter() - t0:.2f}s] System1 -> sel={s1.selected} top={s1.top_prob:.3f} abstain={s1.abstain} imgs={len(initial_images)}",
            flush=True,
        )

        # Optional 1-round Corrective Retrieval (CRAG) + forced visual escalation if abstain/unbound.
        crag_retried = False
        if (
            self.config.pipeline.enable_crag_retry
            and (s1.abstain or s1.unbound)
            and (time.perf_counter() - t0) < self.config.pipeline.watchdog_seconds * 0.35
        ):
            crag_retried = True
            expanded_ev = self.index.search_per_option(
                clean_q.question,
                clean_q.options,
                embedder=self.embedder,
                reranker=self.reranker if rcfg.use_reranker else None,
                glossary=self.glossary,
                total_max_parents=max(rcfg.max_parents + 1, 6),
            )
            if expanded_ev:
                evidence = expanded_ev
            initial_images = self._resolve_images(evidence, clean_q, force_pages=True)
            s1 = self.decision_engine.score_options(clean_q, route, evidence, image_paths=initial_images)

        retrieved_pages = list(dict.fromkeys(chunk.page for chunk in evidence))

        # Fast-Path exit (only in `fast` mode with strict calibrated conformal singleton).
        if self._can_fast_path(route, s1, active_mode):
            return FinalAnswer(
                question_id=clean_q.question_id,
                answers=s1.selected,
                q_format=route.q_format,
                q_type=route.q_type,
                has_negation=route.has_negation,
                confidence=round(s1.top_prob, 4),
                fused_scores=dict(s1.option_probs),
                explanation=(
                    f"[Fast-Path System 1 Laya] Độ tin cậy hiệu chỉnh {s1.top_prob:.1%}, "
                    f"margin {s1.margin:.2f}, conformal set = {s1.conformal_set}."
                ),
                cited_pages=retrieved_pages[:3],
                path_taken="fast_path",
                elapsed_seconds=round(time.perf_counter() - t0, 3),
                used_images=list(initial_images),
                crag_retried=crag_retried,
                route=route,
                system1=s1,
                retrieved=evidence,
                formulas=formulas,
            )

        # Steps 6–8 executed under a non-blocking hard Watchdog deadline (default 65s << 90s match limit).
        def _slow_system2_and_judge() -> tuple[System2Result, JudgeVerdict, bool, list[str]]:
            imgs = list(initial_images)
            if route.q_type == "CALCULATION":
                s2 = self._run_calculation_system2(clean_q, evidence, formulas, imgs)
            else:
                s2 = self._run_reasoning_system2(clean_q, route, evidence, s1.conformal_set, imgs, t0)
            print(
                f"[pipeline t={time.perf_counter() - t0:.2f}s] System2 -> sel={s2.selected} ({s2.latency_ms:.0f}ms)",
                flush=True,
            )

            judge = self.decision_engine.judge_claims(
                clean_q,
                route,
                s2.selected,
                s2.claims,
                evidence,
                image_paths=imgs,
                reject_threshold=self.config.pipeline.judge_reject_threshold,
            )
            print(
                f"[pipeline t={time.perf_counter() - t0:.2f}s] Judge -> support={judge.supported_prob:.2f} rejected={judge.rejected}",
                flush=True,
            )

            critique_triggered = False
            if judge.rejected and (time.perf_counter() - t0) < self.config.pipeline.critique_deadline_seconds:
                critique_triggered = True
                # Escalate to actual scanned page images during critique to catch OCR glitches!
                imgs = self._resolve_images(evidence, clean_q, force_pages=True)
                rejected_claims = [
                    pair for pair in judge.claim_scores if pair[1] < self.config.pipeline.judge_reject_threshold
                ] or [(s2.reasoning[:240], judge.supported_prob)]
                crit_prompt = build_critique_prompt(
                    clean_q,
                    route,
                    evidence,
                    s2.selected,
                    s2.reasoning,
                    rejected_claims,
                    used_images=imgs,
                    max_total_chars=self.config.engine.s2_max_context_chars,
                )
                crit_raw = self.reasoner.generate_text(
                    SYSTEM_PROMPT_VI,
                    crit_prompt,
                    image_paths=imgs,
                    temperature=0.0,
                    max_new_tokens=self.config.engine.max_new_tokens,
                )
                crit_parsed = extract_json_object(crit_raw)
                crit_answers = parse_answer_letters(crit_parsed.get("answers"), keys, fallback_text=crit_raw)
                if crit_answers:
                    if route.q_format != "MULTI":
                        crit_answers = [crit_answers[0]]
                    crit_votes = {k: (1.0 if k in crit_answers else 0.0) for k in keys}
                    crit_claims_raw = crit_parsed.get("claims", [])
                    crit_claims = (
                        [str(c).strip() for c in crit_claims_raw if str(c).strip()]
                        if isinstance(crit_claims_raw, list)
                        else []
                    )
                    crit_reasoning = str(crit_parsed.get("reasoning", "")).strip() or crit_raw[:800]
                    crit_pages = [
                        int(p) for p in crit_parsed.get("cited_pages", []) if isinstance(p, (int, float))
                    ]
                    s2 = System2Result(
                        selected=crit_answers,
                        option_votes=crit_votes,
                        reasoning=f"[Sau phản biện RAG Judge] {crit_reasoning}",
                        cited_pages=list(dict.fromkeys(crit_pages or s2.cited_pages)),
                        claims=crit_claims or s2.claims,
                        python_code=s2.python_code,
                        sandbox=s2.sandbox,
                        used_images=imgs,
                        samples=s2.samples + [crit_parsed or {"raw": crit_raw}],
                        latency_ms=s2.latency_ms,
                    )
                    judge = self.decision_engine.judge_claims(
                        clean_q,
                        route,
                        s2.selected,
                        s2.claims,
                        evidence,
                        image_paths=imgs,
                        reject_threshold=self.config.pipeline.judge_reject_threshold,
                    )
            return s2, judge, critique_triggered, imgs

        remaining = max(0.05, self.config.pipeline.watchdog_seconds - (time.perf_counter() - t0))
        executor = ThreadPoolExecutor(max_workers=1)
        future = executor.submit(_slow_system2_and_judge)
        try:
            s2, judge, critique_triggered, final_images = future.result(timeout=remaining)
            executor.shutdown(wait=False)
        except FuturesTimeoutError:
            # Non-blocking shutdown so we immediately return System 1's anytime backup well before 90s!
            executor.shutdown(wait=False, cancel_futures=True)
            return FinalAnswer(
                question_id=clean_q.question_id,
                answers=s1.selected,
                q_format=route.q_format,
                q_type=route.q_type,
                has_negation=route.has_negation,
                confidence=round(s1.top_prob, 4),
                fused_scores=dict(s1.option_probs),
                explanation=(
                    f"[Watchdog Fallback @ {self.config.pipeline.watchdog_seconds:.0f}s] "
                    "System 2 vượt hạn an toàn; tự động trả đáp án dự phòng hiệu chỉnh từ Laya System 1."
                ),
                cited_pages=retrieved_pages[:3],
                path_taken="watchdog_fallback",
                elapsed_seconds=round(time.perf_counter() - t0, 3),
                used_images=list(initial_images),
                crag_retried=crag_retried,
                route=route,
                system1=s1,
                retrieved=evidence,
                formulas=formulas,
            )

        answers, fused_scores, confidence = self._fuse_decisions(keys, route, s1, s2, judge)
        cited_pages = list(dict.fromkeys(s2.cited_pages or retrieved_pages[:3]))
        path_taken = "system2_calc" if route.q_type == "CALCULATION" else "system2_rag"

        return FinalAnswer(
            question_id=clean_q.question_id,
            answers=answers,
            q_format=route.q_format,
            q_type=route.q_type,
            has_negation=route.has_negation,
            confidence=confidence,
            fused_scores=fused_scores,
            explanation=s2.reasoning,
            cited_pages=cited_pages,
            path_taken=path_taken,
            elapsed_seconds=round(time.perf_counter() - t0, 3),
            used_images=final_images,
            crag_retried=crag_retried,
            critique_triggered=critique_triggered,
            route=route,
            system1=s1,
            system2=s2,
            judge=judge,
            retrieved=evidence,
            formulas=formulas,
        )


def build_pipeline_from_config(
    config: AppConfig,
    *,
    mock: bool = False,
    load_dense_models: bool = True,
) -> DualProcessRAGPipeline:
    """Instantiate the full offline pipeline according to the active YAML profile."""
    index = HybridKnowledgeIndex(config.paths.index_dir)
    calibration = CalibrationParams.load(config.paths.calibration_path)

    if mock or config.engine.backend == "mock":
        engine = MockDualEngine()
        return DualProcessRAGPipeline(
            config=config,
            index=index,
            decision_engine=engine,
            reasoner=engine,
            embedder=None,
            reranker=None,
        )

    embedder: Embedder | None = None
    reranker: Reranker | None = None
    if load_dense_models and index.stats()["has_dense"]:
        embedder = BGEM3Embedder(
            config.retrieval.embed_model_id,
            device=config.retrieval.embed_device,
            batch_size=config.retrieval.embed_batch_size,
        )
    if load_dense_models and config.retrieval.use_reranker:
        reranker = BGEReranker(
            config.retrieval.reranker_model_id,
            device=config.retrieval.reranker_device,
            batch_size=config.retrieval.rerank_batch_size,
        )

    if config.engine.backend == "vega_u":
        unified = UnifiedQwenVegaEngine(config.engine, calibration=calibration)
        unified.load()  # Eagerly load once at startup so the first user question stays fast.
        return DualProcessRAGPipeline(
            config=config,
            index=index,
            decision_engine=unified,
            reasoner=unified,
            embedder=embedder,
            reranker=reranker,
        )
    raise ValueError(f"Unsupported engine backend: {config.engine.backend!r}. Expected 'vega_u' or 'mock'.")
