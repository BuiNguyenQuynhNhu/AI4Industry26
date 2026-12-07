from __future__ import annotations

from abc import ABC, abstractmethod
import contextlib
from typing import Any, Iterator, Mapping, Sequence

from src.schemas import JudgeVerdict, QuestionInput, RetrievedChunk, RouteDecision, System1Decision


class BaseDecisionEngine(ABC):
    """Abstract interface for System 1 (Laya 0.5 vega-U)."""

    @abstractmethod
    def route_question(self, q: QuestionInput) -> RouteDecision: ...

    @abstractmethod
    def score_options(
        self,
        q: QuestionInput,
        route: RouteDecision,
        evidence: Sequence[RetrievedChunk],
        *,
        image_paths: Sequence[str] = (),
    ) -> System1Decision: ...

    @abstractmethod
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
    ) -> JudgeVerdict: ...

    def parameter_breakdown(self) -> dict[str, int]:
        return {}


class BaseReasoner(ABC):
    """Abstract interface for System 2 autoregressive multimodal reasoning (Qwen/Qwen3.5-4B)."""

    @abstractmethod
    def generate_text(
        self,
        system_prompt: str,
        user_prompt: str,
        *,
        image_paths: Sequence[str] = (),
        temperature: float = 0.0,
        max_new_tokens: int = 640,
    ) -> str: ...

    def parameter_breakdown(self) -> dict[str, int]:
        return {}


def count_unique_torch_params(named_modules: Mapping[str, Any]) -> tuple[int, dict[str, int], dict[str, int]]:
    """Count total unique PyTorch parameters deduplicated by storage pointer & object id.

    Returns:
        (unique_total, per_component_total, per_component_newly_counted)
    """
    seen_ids: set[tuple[int, int, tuple[int, ...]]] = set()
    per_total: dict[str, int] = {}
    per_unique: dict[str, int] = {}
    grand_total = 0

    for label, mod in named_modules.items():
        if mod is None or not hasattr(mod, "parameters"):
            per_total[label] = 0
            per_unique[label] = 0
            continue
        comp_total = 0
        comp_new = 0
        for param in mod.parameters():
            numel = int(param.numel())
            # Note: bitsandbytes 4-bit Params4bit store packed bytes; recover logical element count if present.
            if hasattr(param, "quant_state") and getattr(param.quant_state, "shape", None) is not None:
                logical = 1
                for dim in param.quant_state.shape:
                    logical *= int(dim)
                numel = max(numel, logical)
            comp_total += numel
            try:
                ptr = int(param.data_ptr())
            except Exception:
                ptr = id(param)
            sig = (ptr, numel, tuple(int(s) for s in param.shape))
            if sig not in seen_ids:
                seen_ids.add(sig)
                comp_new += numel
                grand_total += numel
        per_total[label] = comp_total
        per_unique[label] = comp_new

    return grand_total, per_total, per_unique


@contextlib.contextmanager
def suspend_forward_hooks(model: Any) -> Iterator[None]:
    """Temporarily detach vegaml's StopForward early-exit hooks while running `.generate()`."""
    saved: list[tuple[Any, dict[Any, Any]]] = []
    if model is not None and hasattr(model, "modules"):
        for mod in model.modules():
            hooks = getattr(mod, "_forward_hooks", None)
            if hooks:
                saved.append((mod, dict(hooks)))
                hooks.clear()
    try:
        yield
    finally:
        for mod, hooks in saved:
            mod._forward_hooks.update(hooks)


def resize_image_if_needed(image_path: str, max_side: int) -> Any:
    """Load an RGB PIL Image resized so max(width, height) <= max_side."""
    from PIL import Image

    with Image.open(image_path) as img:
        rgb = img.convert("RGB")
        w, h = rgb.size
        longest = max(w, h)
        if longest > max_side > 0:
            scale = max_side / float(longest)
            rgb = rgb.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.Resampling.LANCZOS)
        return rgb.copy()
