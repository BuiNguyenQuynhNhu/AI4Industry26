from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any, Literal

QuestionType = Literal["FACTUAL", "CALCULATION", "VISUAL_TABLE", "COMPARISON"]
QuestionFormat = Literal["SINGLE", "MULTI", "TRUE_FALSE"]


@dataclass
class QuestionInput:
    question: str
    options: dict[str, str]
    question_id: str = ""
    format_hint: QuestionFormat | None = None
    image_paths: list[str] = field(default_factory=list)

    def normalized_options(self) -> dict[str, str]:
        return {key.strip().upper(): value.strip() for key, value in self.options.items() if value.strip()}


@dataclass
class RouteDecision:
    q_type: QuestionType
    q_format: QuestionFormat
    has_negation: bool
    type_probs: dict[str, float] = field(default_factory=dict)
    format_probs: dict[str, float] = field(default_factory=dict)
    negation_prob: float = 0.0
    needs_visual: bool = False
    raw: dict[str, Any] = field(default_factory=dict)


@dataclass
class ParentChunk:
    parent_id: str
    source: str
    page: int
    chapter: str
    section: str
    text: str
    has_table: bool = False
    has_figure: bool = False
    image_refs: list[str] = field(default_factory=list)
    table_ids: list[str] = field(default_factory=list)


@dataclass
class ChildChunk:
    child_id: str
    parent_id: str
    source: str
    page: int
    heading_prefix: str
    text: str
    chunk_kind: str = "text"  # text | table | figure | formula
    has_table: bool = False
    has_figure: bool = False
    image_refs: list[str] = field(default_factory=list)


@dataclass
class RetrievedChunk:
    child_id: str
    parent_id: str
    source: str
    page: int
    heading_prefix: str
    child_text: str
    parent_text: str
    rrf_score: float
    rerank_score: float | None = None
    sparse_rank: int | None = None
    dense_rank: int | None = None
    has_table: bool = False
    has_figure: bool = False
    image_refs: list[str] = field(default_factory=list)


@dataclass
class FormulaEntry:
    id: str
    protocol: str
    name: str
    keywords: list[str]
    formula: str
    variables: dict[str, str] = field(default_factory=dict)
    pitfalls: list[str] = field(default_factory=list)
    notes: str = ""
    page: int | None = None
    score: float = 0.0


@dataclass
class System1Decision:
    option_probs: dict[str, float]
    selected: list[str]
    conformal_set: list[str]
    abstain: bool = False
    unbound: bool = False
    evidence_score: float = 1.0
    used_images: list[str] = field(default_factory=list)
    mode: Literal["choice", "bool"] = "choice"
    latency_ms: float = 0.0
    raw: dict[str, Any] = field(default_factory=dict)

    @property
    def top_prob(self) -> float:
        return max(self.option_probs.values(), default=0.0)

    @property
    def margin(self) -> float:
        ordered = sorted(self.option_probs.values(), reverse=True)
        if not ordered:
            return 0.0
        if len(ordered) == 1:
            return ordered[0]
        return ordered[0] - ordered[1]


@dataclass
class SandboxOutcome:
    ok: bool
    value: float | None = None
    unit: str | None = None
    stdout: str = ""
    variables: dict[str, Any] = field(default_factory=dict)
    error: str | None = None
    matched_option: str | None = None
    option_distances: dict[str, float] = field(default_factory=dict)
    latency_ms: float = 0.0


@dataclass
class System2Result:
    selected: list[str]
    option_votes: dict[str, float]
    reasoning: str
    cited_pages: list[int] = field(default_factory=list)
    claims: list[str] = field(default_factory=list)
    python_code: str | None = None
    sandbox: SandboxOutcome | None = None
    used_images: list[str] = field(default_factory=list)
    samples: list[dict[str, Any]] = field(default_factory=list)
    latency_ms: float = 0.0


@dataclass
class JudgeVerdict:
    supported_prob: float
    option_support: dict[str, float]
    claim_scores: list[tuple[str, float]] = field(default_factory=list)
    rejected: bool = False
    used_images: list[str] = field(default_factory=list)
    latency_ms: float = 0.0


@dataclass
class FinalAnswer:
    question_id: str
    answers: list[str]
    q_format: QuestionFormat
    q_type: QuestionType
    has_negation: bool
    confidence: float
    fused_scores: dict[str, float]
    explanation: str
    cited_pages: list[int]
    path_taken: str  # fast_path | system2_rag | system2_calc | watchdog_fallback
    elapsed_seconds: float
    used_images: list[str] = field(default_factory=list)
    crag_retried: bool = False
    critique_triggered: bool = False
    route: RouteDecision | None = None
    system1: System1Decision | None = None
    system2: System2Result | None = None
    judge: JudgeVerdict | None = None
    retrieved: list[RetrievedChunk] = field(default_factory=list)
    formulas: list[FormulaEntry] = field(default_factory=list)

    @property
    def answer_text(self) -> str:
        return ", ".join(self.answers)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
