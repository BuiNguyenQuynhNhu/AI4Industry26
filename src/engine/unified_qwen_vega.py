from __future__ import annotations

import os
import time
import warnings
from pathlib import Path
from typing import Any, Mapping, Sequence

from src.calibration import (
    CalibrationParams,
    predict_conformal_set,
    scale_binary_prob,
    scale_choice_probs,
)
from src.config import EngineConfig
from src.engine.base import (
    BaseDecisionEngine,
    BaseReasoner,
    count_unique_torch_params,
    resize_image_if_needed,
    suspend_forward_hooks,
)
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
)


def _extract_vega_answer(raw: Mapping[str, Any], key: str) -> Mapping[str, Any]:
    answers = raw.get("answers", raw)
    if isinstance(answers, Mapping) and key in answers and isinstance(answers[key], Mapping):
        return answers[key]
    return {}


def _extract_probs(entry: Mapping[str, Any], expected_keys: Sequence[str]) -> dict[str, float]:
    raw_probs = entry.get("probs") or entry.get("probabilities") or entry.get("distribution") or {}
    if isinstance(raw_probs, Mapping) and raw_probs:
        out = {k: float(raw_probs.get(k, raw_probs.get(k.lower(), 0.0))) for k in expected_keys}
        total = sum(out.values())
        if total > 0:
            return {k: v / total for k, v in out.items()}
    choice = str(entry.get("choice", "")).upper()
    if choice in expected_keys:
        base = 0.70
        rem = (1.0 - base) / max(1, len(expected_keys) - 1)
        return {k: (base if k == choice else rem) for k in expected_keys}
    uniform = 1.0 / max(1, len(expected_keys))
    return {k: uniform for k in expected_keys}


def _extract_bool_prob(entry: Mapping[str, Any]) -> float:
    # vegaml 0.20+ returns `entry["boolean"] = P(True)` and `entry["probs"] = {"False": p0, "True": p1}`.
    for field in ("boolean", "p_true", "prob", "probability"):
        if field in entry and isinstance(entry[field], (int, float)):
            return min(max(float(entry[field]), 0.0), 1.0)
    raw_probs = entry.get("probs") or entry.get("probabilities") or {}
    if isinstance(raw_probs, Mapping):
        for true_key in ("True", "true", True, "yes", "Yes", "1"):
            if true_key in raw_probs:
                return min(max(float(raw_probs[true_key]), 0.0), 1.0)
    if "confidence" in entry and isinstance(entry["confidence"], (int, float)):
        val = float(entry["confidence"])
        if entry.get("value") is False:
            return min(max(1.0 - val, 0.0), 1.0)
        return min(max(val, 0.0), 1.0)
    return 0.5


def _find_torch_generative_model(root_obj: Any, max_depth: int = 4) -> Any:
    """Locate the loaded HuggingFace causal/multimodal model inside a vegaml instance without reloading."""
    visited: set[int] = set()
    queue: list[tuple[Any, int]] = [(root_obj, 0)]
    preferred_attrs = ("model", "_model", "reader", "_reader", "backbone", "_backbone", "llm", "engine", "_engine")

    while queue:
        obj, depth = queue.pop(0)
        if obj is None or id(obj) in visited or depth > max_depth:
            continue
        visited.add(id(obj))
        if hasattr(obj, "generate") and hasattr(obj, "parameters") and callable(getattr(obj, "generate")):
            return obj
        for attr in preferred_attrs:
            child = getattr(obj, attr, None)
            if child is not None and id(child) not in visited:
                queue.append((child, depth + 1))
        if hasattr(obj, "__dict__"):
            for key, child in vars(obj).items():
                if not key.startswith("__") and id(child) not in visited:
                    queue.append((child, depth + 1))
    return None


def _find_processor_or_tokenizer(root_obj: Any, max_depth: int = 4) -> Any:
    visited: set[int] = set()
    queue: list[tuple[Any, int]] = [(root_obj, 0)]
    preferred_attrs = (
        "proc",
        "_proc",
        "processor",
        "_processor",
        "tok",
        "_tok",
        "tokenizer",
        "_tokenizer",
        "engine",
        "_engine",
        "reader",
        "_reader",
    )
    while queue:
        obj, depth = queue.pop(0)
        if obj is None or id(obj) in visited or depth > max_depth:
            continue
        visited.add(id(obj))
        if hasattr(obj, "apply_chat_template") and hasattr(obj, "decode"):
            return obj
        for attr in preferred_attrs:
            child = getattr(obj, attr, None)
            if child is not None and id(child) not in visited:
                queue.append((child, depth + 1))
        if hasattr(obj, "__dict__"):
            for key, child in vars(obj).items():
                if not key.startswith("__") and id(child) not in visited:
                    queue.append((child, depth + 1))
    return None


class UnifiedQwenVegaEngine(BaseDecisionEngine, BaseReasoner):
    """Single-process engine sharing ONE Qwen/Qwen3.5-4B backbone between Laya 0.5 (vega-U) and System 2."""

    def __init__(
        self,
        config: EngineConfig,
        *,
        calibration: CalibrationParams | None = None,
    ):
        self.config = config
        self.calibration = calibration or CalibrationParams()
        self._vega: Any = None
        self._shared_model: Any = None
        self._processor: Any = None
        self._is_loaded = False
        self._shared_verified = False

    def load(self) -> None:
        if self._is_loaded:
            return
        if self.config.offline_only:
            os.environ["HF_HUB_OFFLINE"] = "1"
            os.environ["TRANSFORMERS_OFFLINE"] = "1"

        import torch
        import vegaml  # Laya 0.5 universal decision engine backend (Apache 2.0)
        from transformers import AutoProcessor

        target = self.config.vega_preset_or_port
        load_kwargs: dict[str, Any] = {}
        if self.config.dtype == "bfloat16":
            torch_dtype = torch.bfloat16
        elif self.config.dtype == "float16":
            torch_dtype = torch.float16
        else:
            torch_dtype = torch.float32

        # Prefer local port directory generated via vegaml.attach(); otherwise load preset ("4b" / "0.8b").
        if Path(target).is_dir():
            self._vega = vegaml.load(str(target), **load_kwargs)
        else:
            self._vega = vegaml.load(target, **load_kwargs)

        # Reuse the exact same Qwen3.5-4B PyTorch instance already held by vegaml!
        found_model = _find_torch_generative_model(self._vega)
        if found_model is not None:
            self._shared_model = found_model
            self._shared_verified = True
        elif self.config.strict_single_instance:
            raise RuntimeError(
                "Could not locate a shared .generate()-capable Qwen model inside vegaml instance while "
                "strict_single_instance=true. Run `python scripts/probe_vegau.py` to inspect your installed "
                "vegaml attributes."
            )
        else:
            warnings.warn(
                "Falling back to separate AutoModelForImageTextToText load because vegaml did not expose "
                "an underlying .generate() model. Verify total VRAM & <=7B compliance!",
                RuntimeWarning,
                stacklevel=2,
            )
            from transformers import AutoModelForImageTextToText

            model_kwargs: dict[str, Any] = {
                "torch_dtype": torch_dtype,
                "device_map": self.config.device_map,
                "local_files_only": self.config.offline_only,
            }
            if self.config.quantization in {"4bit", "8bit"}:
                from transformers import BitsAndBytesConfig

                model_kwargs["quantization_config"] = BitsAndBytesConfig(
                    load_in_4bit=(self.config.quantization == "4bit"),
                    load_in_8bit=(self.config.quantization == "8bit"),
                    bnb_4bit_compute_dtype=torch_dtype,
                    bnb_4bit_quant_type="nf4",
                    bnb_4bit_use_double_quant=True,
                )
            self._shared_model = AutoModelForImageTextToText.from_pretrained(
                self.config.reader_model_id,
                **model_kwargs,
            )
            self._shared_verified = False

        self._processor = _find_processor_or_tokenizer(self._vega)
        if self._processor is None:
            self._processor = AutoProcessor.from_pretrained(
                self.config.reader_model_id,
                local_files_only=self.config.offline_only,
            )
        self._is_loaded = True

    @property
    def is_weight_shared(self) -> bool:
        return self._shared_verified

    def _call_vega(
        self,
        state: str | Mapping[str, Any],
        questions: Mapping[str, Any],
        *,
        image_paths: Sequence[str] = (),
    ) -> dict[str, Any]:
        self.load()
        valid_imgs = [p for p in image_paths if Path(p).is_file()]
        if valid_imgs and hasattr(self._vega, "decide_image"):
            # vegaml defaults VegaVision to float32 (~3.4 GB for 0.8B); pre-init in fp16/bf16 on CUDA to halve VRAM.
            if getattr(self._vega, "_vision", None) is None and hasattr(self._vega, "engine"):
                try:
                    import torch
                    from vegaml._vision import VegaVision

                    if torch.cuda.is_available():
                        v_dtype = torch.bfloat16 if self.config.dtype == "bfloat16" else torch.float16
                        self._vega._vision = VegaVision(
                            self._vega.engine.model_dir,
                            backbone=self._vega.engine.backbone,
                            device="cuda",
                            dtype=v_dtype,
                            max_pixels=min(1024 * 32 * 32, self.config.max_image_side * self.config.max_image_side),
                        )
                except Exception:
                    pass
            pil_img = resize_image_if_needed(valid_imgs[0], self.config.max_image_side)
            try:
                return dict(self._vega.decide_image(pil_img, questions, state=state))
            except TypeError:
                # Some vegaml builds take (image, questions) with text folded into question instructions.
                enriched = {
                    k: {
                        **dict(v),
                        "instructions": f"{v.get('instructions', '')}\nNgữ cảnh bổ sung:\n{str(state)[:4000]}".strip(),
                    }
                    for k, v in questions.items()
                }
                return dict(self._vega.decide_image(pil_img, enriched))

        if hasattr(self._vega, "decide"):
            return dict(self._vega.decide(state, questions))
        if hasattr(self._vega, "predict"):
            return dict(self._vega.predict(state, questions))
        raise RuntimeError("Loaded vegaml instance provides neither decide() nor predict().")

    def route_question(self, q: QuestionInput) -> RouteDecision:
        opts = q.normalized_options()
        opt_text = "\n".join(f"{k}) {v}" for k, v in opts.items())
        state = f"Câu hỏi: {q.question}\nCác phương án:\n{opt_text}"
        # Single choice question for q_type; q_format & negation are deterministic/explicit in Vietnamese MCQ
        # (avoids zero-shot boolean false-positives inverting option probabilities and cuts 3 prefills -> 1).
        questions = {
            "q_type": {
                "type": "choice",
                "instructions": "Phân loại dạng câu hỏi kỹ thuật mạng truyền thông công nghiệp:",
                "criteria": {
                    "FACTUAL": "Tra cứu kiến thức, định nghĩa, chuẩn mạng, thông số trực tiếp",
                    "CALCULATION": "Yêu cầu tính toán số học, thời gian truyền, khoảng lặng, hiệu suất, chiều dài cáp, dB, bit stuffing",
                    "VISUAL_TABLE": "Liên quan đến hình vẽ, sơ đồ, biểu đồ thời gian, dạng sóng, cấu trúc khung bit hoặc bảng so sánh",
                    "COMPARISON": "So sánh sự khác biệt giữa hai hay nhiều chuẩn/giao thức",
                },
            },
        }

        raw = self._call_vega(state, questions)
        type_entry = _extract_vega_answer(raw, "q_type")
        type_probs = _extract_probs(type_entry, ["FACTUAL", "CALCULATION", "VISUAL_TABLE", "COMPARISON"])

        # Combine System 1 router probabilities with deterministic safety heuristics.
        q_type: QuestionType = max(type_probs.items(), key=lambda kv: kv[1])[0]  # type: ignore[assignment]
        if detect_calc_heuristic(q.question, opts) and type_probs.get("CALCULATION", 0.0) >= 0.20:
            q_type = "CALCULATION"
        elif detect_visual_heuristic(q.question) and q_type == "FACTUAL":
            q_type = "VISUAL_TABLE"

        heuristic_fmt = detect_format_heuristic(q.question, opts)
        q_format: QuestionFormat = q.format_hint if q.format_hint is not None else heuristic_fmt
        fmt_probs = {q_format: 1.0}

        has_negation = detect_negation_heuristic(q.question)
        neg_prob = 1.0 if has_negation else 0.0
        needs_visual = (q_type == "VISUAL_TABLE") or detect_visual_heuristic(q.question) or bool(q.image_paths)

        return RouteDecision(
            q_type=q_type,
            q_format=q_format,
            has_negation=has_negation,
            type_probs=type_probs,
            format_probs=fmt_probs,
            negation_prob=round(neg_prob, 4),
            needs_visual=needs_visual,
            raw=raw,
        )

    def score_options(
        self,
        q: QuestionInput,
        route: RouteDecision,
        evidence: Sequence[RetrievedChunk],
        *,
        image_paths: Sequence[str] = (),
    ) -> System1Decision:
        start = time.perf_counter()
        opts = q.normalized_options()
        keys = list(opts.keys())
        if not keys:
            return System1Decision(
                option_probs={},
                selected=[],
                conformal_set=[],
                abstain=True,
                evidence_score=0.0,
                latency_ms=(time.perf_counter() - start) * 1000.0,
            )
        used_imgs = [p for p in image_paths if Path(p).is_file()][: self.config.max_images_per_call]

        # Use compact child chunks within `s1_max_context_chars` so vegaml prefills stay fast (~1-2s).
        max_ctx = max(600, int(self.config.s1_max_context_chars))
        parts: list[str] = []
        used_chars = 0
        for chunk in evidence:
            snippet = f"[Trang {chunk.page}] {chunk.child_text.strip()}"
            if used_chars + len(snippet) > max_ctx:
                rem = max_ctx - used_chars
                if rem > 160:
                    parts.append(snippet[:rem])
                break
            parts.append(snippet)
            used_chars += len(snippet) + 2
        context_text = "\n\n".join(parts) or "(Không có bằng chứng.)"

        if route.q_format in {"MULTI", "TRUE_FALSE"} or route.has_negation:
            questions: dict[str, Any] = {
                f"opt_{k}": {
                    "type": "boolean",
                    "instructions": (
                        f"Dựa trên tài liệu trích dẫn, mệnh đề sau cho câu hỏi '{q.question}' "
                        f"có ĐÚNG sự thật không: ({k}) {opts[k]}"
                    ),
                }
                for k in keys
            }
            questions["evidence_ok"] = {
                "type": "boolean",
                "instructions": "Tài liệu cung cấp có đủ căn cứ rõ ràng để trả lời câu hỏi này không?",
            }
            raw = self._call_vega(context_text, questions, image_paths=used_imgs)
            ev_entry = _extract_vega_answer(raw, "evidence_ok")
            ev_score = _extract_bool_prob(ev_entry)

            truth_probs = {
                k: scale_binary_prob(
                    _extract_bool_prob(_extract_vega_answer(raw, f"opt_{k}")),
                    self.calibration.binary_temperature,
                )
                for k in keys
            }
            abstain = bool(ev_entry.get("abstain", False)) or ev_score < 0.35
            unbound = bool(ev_entry.get("unbound", False))

            if route.has_negation and route.q_format == "SINGLE":
                # Invert truth probability: option least supported is the best "NOT TRUE" answer.
                false_scores = {k: max(1e-4, 1.0 - truth_probs[k]) for k in keys}
                denom = sum(false_scores.values())
                option_probs = {k: v / denom for k, v in false_scores.items()}
                conformal_set = predict_conformal_set(option_probs, self.calibration.conformal_q_hat)
                selected = [max(option_probs.items(), key=lambda kv: kv[1])[0]]
                mode = "choice"
            else:
                option_probs = truth_probs
                thresh = self.calibration.multi_select_threshold
                if route.q_format == "TRUE_FALSE":
                    selected = [max(option_probs.items(), key=lambda kv: kv[1])[0]]
                    conformal_set = predict_conformal_set(
                        scale_choice_probs(option_probs, 1.0), self.calibration.conformal_q_hat
                    )
                else:
                    selected = [k for k in keys if option_probs[k] >= thresh]
                    if not selected and keys:
                        selected = [max(option_probs.items(), key=lambda kv: kv[1])[0]]
                    conformal_set = [k for k in keys if option_probs[k] >= max(0.25, thresh - 0.25)]
                mode = "bool"
        else:
            questions = {
                "answer": {
                    "type": "choice",
                    "instructions": f"Chọn ĐÚNG MỘT đáp án dựa trên tài liệu cho câu hỏi: {q.question}",
                    "criteria": {k: opts[k] for k in keys},
                },
            }
            raw = self._call_vega(context_text, questions, image_paths=used_imgs)
            ans_entry = _extract_vega_answer(raw, "answer")
            ev_score = float(ans_entry.get("confidence", 0.5))

            raw_probs = _extract_probs(ans_entry, keys)
            option_probs = scale_choice_probs(raw_probs, self.calibration.choice_temperature)
            native_conformal = ans_entry.get("prediction_set") or ans_entry.get("conformal_set")
            if isinstance(native_conformal, list) and native_conformal:
                conformal_set = [str(x).upper() for x in native_conformal if str(x).upper() in opts]
            else:
                conformal_set = predict_conformal_set(option_probs, self.calibration.conformal_q_hat)
            if not conformal_set and keys:
                conformal_set = [max(option_probs.items(), key=lambda kv: kv[1])[0]]

            selected = [max(option_probs.items(), key=lambda kv: kv[1])[0]] if keys else []
            abstain = bool(ans_entry.get("abstain", False))
            unbound = bool(ans_entry.get("unbound", False))
            mode = "choice"

        return System1Decision(
            option_probs={k: round(v, 5) for k, v in option_probs.items()},
            selected=selected,
            conformal_set=conformal_set,
            abstain=abstain,
            unbound=unbound,
            evidence_score=round(ev_score, 4),
            used_images=used_imgs,
            mode=mode,  # type: ignore[arg-type]
            latency_ms=(time.perf_counter() - start) * 1000.0,
            raw=raw,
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
        start = time.perf_counter()
        opts = q.normalized_options()
        used_imgs = [p for p in image_paths if Path(p).is_file()][: self.config.max_images_per_call]
        max_ctx = max(600, int(self.config.s1_max_context_chars))
        parts: list[str] = []
        used_chars = 0
        for chunk in evidence:
            snippet = f"[Trang {chunk.page}] {chunk.child_text.strip()}"
            if used_chars + len(snippet) > max_ctx:
                rem = max_ctx - used_chars
                if rem > 160:
                    parts.append(snippet[:rem])
                break
            parts.append(snippet)
            used_chars += len(snippet) + 2
        context_text = "\n\n".join(parts) or "(Không có bằng chứng.)"

        # Single focused verification call (1 prefill instead of 5-9 separate prefills).
        clean_claims = [c.strip() for c in claims if c.strip()][:1]
        cand_desc = ", ".join(f"({k}) {opts[k]}" for k in candidate_answers if k in opts) or "(chưa chọn)"
        claim_text = clean_claims[0] if clean_claims else f"Đáp án được chọn là: {cand_desc}"
        verb = (
            "là phát biểu SAI / MÂU THUẪN so với"
            if (route.has_negation and route.q_format == "SINGLE")
            else "ĐƯỢC HỖ TRỢ ĐÚNG bởi"
        )
        questions = {
            "verify": {
                "type": "boolean",
                "instructions": (
                    f"Với câu hỏi '{q.question}', kết luận '{cand_desc}' ({claim_text[:240]}) "
                    f"có {verb} tài liệu trích dẫn không?"
                ),
            }
        }
        raw = self._call_vega(context_text, questions, image_paths=used_imgs)
        ver_prob = round(
            scale_binary_prob(
                _extract_bool_prob(_extract_vega_answer(raw, "verify")),
                self.calibration.binary_temperature,
            ),
            4,
        )
        claim_scores = [(claim_text, ver_prob)]
        rest_prob = round(max(0.05, (1.0 - ver_prob) / max(1, len(opts) - len(candidate_answers))), 4)
        option_support = {k: (ver_prob if k in candidate_answers else rest_prob) for k in opts}
        supported_prob = ver_prob
        rejected = supported_prob < reject_threshold

        return JudgeVerdict(
            supported_prob=round(supported_prob, 4),
            option_support=option_support,
            claim_scores=claim_scores,
            rejected=rejected,
            used_images=used_imgs,
            latency_ms=(time.perf_counter() - start) * 1000.0,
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
        self.load()
        import torch

        valid_imgs = [p for p in image_paths[: self.config.max_images_per_call] if Path(p).is_file()]
        active_model = self._shared_model
        active_proc = self._processor

        if valid_imgs:
            # Reuse vegaml's lazy VegaVision model+processor (AutoModelForImageTextToText) when images are attached.
            vision_obj = getattr(self._vega, "_vision", None)
            if vision_obj is not None and hasattr(vision_obj, "model") and hasattr(vision_obj, "proc"):
                active_model = vision_obj.model
                active_proc = vision_obj.proc
            if hasattr(active_proc, "image_processor"):
                content: Any = [
                    {"type": "image", "image": resize_image_if_needed(p, self.config.max_image_side)}
                    for p in valid_imgs
                ] + [{"type": "text", "text": user_prompt}]
            else:
                content = user_prompt
        else:
            # Plain string works across both AutoProcessor and AutoTokenizer.
            content = user_prompt

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": content},
        ]
        inputs = None
        for extra in ({"enable_thinking": False}, {"chat_template_kwargs": {"enable_thinking": False}}, {}):
            try:
                inputs = active_proc.apply_chat_template(
                    messages,
                    add_generation_prompt=True,
                    tokenize=True,
                    return_dict=True,
                    return_tensors="pt",
                    **extra,
                )
                break
            except TypeError:
                continue
        if inputs is None:
            inputs = active_proc.apply_chat_template(
                messages,
                add_generation_prompt=True,
                tokenize=True,
                return_dict=True,
                return_tensors="pt",
            )
        device = getattr(active_model, "device", None)
        if device is not None:
            if hasattr(inputs, "to"):
                inputs = inputs.to(device)
            elif isinstance(inputs, dict):
                inputs = {k: v.to(device) for k, v in inputs.items()}

        gen_kwargs: dict[str, Any] = {
            "max_new_tokens": max_new_tokens,
            "do_sample": temperature > 0.0,
            "repetition_penalty": 1.08,
        }
        if temperature > 0.0:
            gen_kwargs["temperature"] = temperature
            gen_kwargs["top_p"] = 0.9

        with torch.inference_mode(), suspend_forward_hooks(active_model):
            outputs = active_model.generate(**inputs, **gen_kwargs)

        prompt_len = int(inputs["input_ids"].shape[-1])
        gen_ids = outputs[0][prompt_len:]
        raw_special = str(active_proc.decode(gen_ids, skip_special_tokens=False))
        if "</think>" in raw_special:
            import re

            after = raw_special.split("</think>")[-1]
            after = re.sub(r"<\|[^|]+?\|>", "", after)
            after = re.sub(r"</?think>", "", after, flags=re.IGNORECASE)
            return after.strip()
        return str(active_proc.decode(gen_ids, skip_special_tokens=True)).strip()

    def torch_modules(self) -> dict[str, Any]:
        self.load()
        modules: dict[str, Any] = {"qwen_shared_reader": self._shared_model}
        engine_mod = getattr(self._vega, "engine", getattr(self._vega, "_engine", None))
        if engine_mod is not None and hasattr(engine_mod, "parameters"):
            modules["vega_u_engine"] = engine_mod
        port_mod = getattr(self._vega, "port", getattr(self._vega, "_port", None))
        if port_mod is not None and hasattr(port_mod, "parameters"):
            modules["vega_u_port"] = port_mod
        return modules

    def parameter_breakdown(self) -> dict[str, int]:
        total, _, unique = count_unique_torch_params(self.torch_modules())
        return {**unique, "unique_total": total}
