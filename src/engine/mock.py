from __future__ import annotations

import json
from typing import Sequence

from src.engine.base import BaseDecisionEngine, BaseReasoner
from src.schemas import (
    JudgeVerdict,
    QuestionFormat,
    QuestionInput,
    QuestionType,
    RetrievedChunk,
    RouteDecision,
    System1Decision,
)
from src.text_utils import (
    detect_calc_heuristic,
    detect_format_heuristic,
    detect_negation_heuristic,
    detect_visual_heuristic,
    tokenize_for_fts,
)


class MockDualEngine(BaseDecisionEngine, BaseReasoner):
    """Zero-weight deterministic lexical engine for local dry-runs (`--mock`) without GPU weights."""

    def route_question(self, q: QuestionInput) -> RouteDecision:
        opts = q.normalized_options()
        q_type: QuestionType = "FACTUAL"
        if detect_calc_heuristic(q.question, opts):
            q_type = "CALCULATION"
        elif detect_visual_heuristic(q.question):
            q_type = "VISUAL_TABLE"
        q_format: QuestionFormat = q.format_hint or detect_format_heuristic(q.question, opts)
        has_neg = detect_negation_heuristic(q.question)
        return RouteDecision(
            q_type=q_type,
            q_format=q_format,
            has_negation=has_neg,
            type_probs={q_type: 0.95},
            format_probs={q_format: 0.98},
            negation_prob=0.95 if has_neg else 0.02,
            needs_visual=(q_type == "VISUAL_TABLE") or bool(q.image_paths),
        )

    def _overlap(self, option_text: str, evidence_tokens: set[str]) -> float:
        toks = set(tokenize_for_fts(option_text).split())
        if not toks:
            return 0.0
        return len(toks & evidence_tokens) / len(toks)

    def score_options(
        self,
        q: QuestionInput,
        route: RouteDecision,
        evidence: Sequence[RetrievedChunk],
        *,
        image_paths: Sequence[str] = (),
    ) -> System1Decision:
        opts = q.normalized_options()
        ev_toks = set(tokenize_for_fts(" ".join(c.parent_text for c in evidence)).split())
        raw = {k: 0.05 + self._overlap(v, ev_toks) for k, v in opts.items()}
        if route.has_negation and route.q_format == "SINGLE":
            raw = {k: max(0.05, 1.1 - score) for k, score in raw.items()}
        if route.q_format == "MULTI":
            probs = {k: round(min(0.95, raw[k]), 4) for k in opts}
            selected = [k for k, p in probs.items() if p >= 0.50] or ([max(probs, key=probs.get)] if probs else [])
            return System1Decision(
                option_probs=probs,
                selected=selected,
                conformal_set=list(opts.keys()),
                abstain=not bool(evidence),
                used_images=list(image_paths),
                mode="bool",
                latency_ms=1.0,
            )
        total = sum(raw.values()) or 1.0
        probs = {k: round(v / total, 4) for k, v in raw.items()}
        best = max(probs, key=probs.get) if probs else ""
        conformal = sorted(probs, key=probs.get, reverse=True)[:2] if len(probs) >= 2 else list(probs)
        return System1Decision(
            option_probs=probs,
            selected=[best] if best else [],
            conformal_set=conformal,
            abstain=not bool(evidence),
            used_images=list(image_paths),
            mode="choice",
            latency_ms=1.0,
        )

    def judge_claims(
        self,
        q: QuestionInput,
        route: RouteDecision,
        candidate_answers: Sequence[str],
        claims: Sequence[str],
        evidence: Sequence[RetrievedChunk],
        *,
        image_paths: Sequence[str] = (),
        reject_threshold: float = 0.40,
    ) -> JudgeVerdict:
        score = 0.85 if evidence else 0.30
        opts = q.normalized_options()
        return JudgeVerdict(
            supported_prob=score,
            option_support={k: (score if k in candidate_answers else 0.2) for k in opts},
            claim_scores=[(c, score) for c in claims],
            rejected=score < reject_threshold,
            used_images=list(image_paths),
            latency_ms=1.0,
        )

    def generate_text(
        self,
        system_prompt: str,
        user_prompt: str,
        *,
        image_paths: Sequence[str] = (),
        temperature: float = 0.0,
        max_new_tokens: int = 640,
    ) -> str:
        return json.dumps(
            {
                "answers": ["A"],
                "reasoning": "[MOCK] Chế độ chạy thử không cần GPU weights.",
                "claims": ["Mock grounded claim."],
                "cited_pages": [1],
            },
            ensure_ascii=False,
        )
