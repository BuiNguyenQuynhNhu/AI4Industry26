from __future__ import annotations

import os
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent


@dataclass
class PathsConfig:
    pdf_path: Path
    corpus_dir: Path
    glossary_path: Path
    formula_registry_path: Path
    page_images_dir: Path
    page_crops_dir: Path
    index_dir: Path
    calibration_path: Path


@dataclass
class EngineConfig:
    backend: str = "vega_u"
    reader_model_id: str = "Qwen/Qwen3.5-4B"
    vega_preset_or_port: str = "4b"
    quantization: str = "4bit"
    dtype: str = "float16"
    device_map: str = "auto"
    strict_single_instance: bool = True
    offline_only: bool = True
    max_new_tokens: int = 640
    temperature_sc: float = 0.25
    max_image_side: int = 1280
    max_images_per_call: int = 2
    s1_max_context_chars: int = 4000
    s2_max_context_chars: int = 6000


@dataclass
class RetrievalConfig:
    embed_model_id: str = "BAAI/bge-m3"
    embed_device: str = "cuda"
    use_reranker: bool = True
    reranker_model_id: str = "BAAI/bge-reranker-v2-m3"
    reranker_device: str = "cuda"
    rrf_k: int = 60
    sparse_top_k: int = 40
    dense_top_k: int = 40
    fused_top_k: int = 30
    rerank_top_k: int = 10
    embed_batch_size: int = 16
    rerank_batch_size: int = 16
    max_parents: int = 5
    child_max_tokens: int = 320
    child_overlap_tokens: int = 50


@dataclass
class FusionWeights:
    system1: float = 0.25
    system2: float = 0.50
    judge: float = 0.25


@dataclass
class PipelineConfig:
    mode: str = "accuracy"
    match_limit_seconds: float = 90.0
    watchdog_seconds: float = 65.0
    critique_deadline_seconds: float = 45.0
    fast_path_min_prob: float = 0.92
    fast_path_min_margin: float = 0.35
    multi_select_threshold: float = 0.55
    judge_reject_threshold: float = 0.40
    enable_crag_retry: bool = True
    enable_visual_escalation: bool = True
    self_consistency_k: int = 2
    sandbox_timeout_seconds: float = 2.0
    fusion_weights: FusionWeights = field(default_factory=FusionWeights)
    param_limit: int = 7_000_000_000


@dataclass
class AppConfig:
    profile_name: str
    variant: str
    paths: PathsConfig
    engine: EngineConfig
    retrieval: RetrievalConfig
    pipeline: PipelineConfig


def _resolve_path(root: Path, raw: str) -> Path:
    path = Path(raw)
    return path if path.is_absolute() else (root / path)


def _apply_offline_env(offline_only: bool) -> None:
    if offline_only:
        os.environ.setdefault("HF_HUB_OFFLINE", "1")
        os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
        os.environ.setdefault("HF_DATASETS_OFFLINE", "1")


def detect_auto_profile() -> str:
    try:
        out = subprocess.check_output(
            ["nvidia-smi", "--query-gpu=memory.total", "--format=csv,noheader,nounits"],
            text=True,
            stderr=subprocess.DEVNULL,
            timeout=5,
        ).strip()
        if out:
            vram_mb = int(float(out.splitlines()[0].strip()))
            if vram_mb >= 40_000:
                return "comp_l40"
            if vram_mb >= 22_000:
                return "comp_24gb"
            if vram_mb >= 10_000:
                return "comp_16gb"
    except Exception:
        pass
    return "dev_local"


def load_config(
    profile_or_path: str | Path | None = None,
    *,
    root: Path | None = None,
) -> AppConfig:
    base_root = root or REPO_ROOT
    target = profile_or_path or os.getenv("AI4I_PROFILE", "auto")
    if str(target).strip().lower() == "auto":
        target = detect_auto_profile()
    candidate = Path(target)
    if candidate.suffix in {".yaml", ".yml"} and candidate.is_file():
        config_path = candidate
    else:
        config_path = base_root / "configs" / f"{target}.yaml"
    if not config_path.is_file():
        raise FileNotFoundError(f"Profile config not found: {config_path}")

    raw: dict[str, Any] = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    paths_raw = raw.get("paths", {})
    engine_raw = dict(raw.get("engine", {}))
    retrieval_raw = dict(raw.get("retrieval", {}))
    pipeline_raw = dict(raw.get("pipeline", {}))
    fusion_raw = dict(pipeline_raw.pop("fusion_weights", {}))

    # Optional environment variable overrides for Docker / competition launch.
    if os.getenv("AI4I_BACKEND"):
        engine_raw["backend"] = os.environ["AI4I_BACKEND"]
    if os.getenv("AI4I_MODE"):
        pipeline_raw["mode"] = os.environ["AI4I_MODE"]
    if os.getenv("AI4I_OFFLINE") is not None:
        engine_raw["offline_only"] = os.environ["AI4I_OFFLINE"].strip().lower() in {
            "1",
            "true",
            "yes",
        }
    if os.getenv("AI4I_USE_RERANKER") is not None:
        retrieval_raw["use_reranker"] = os.environ["AI4I_USE_RERANKER"].strip().lower() in {
            "1",
            "true",
            "yes",
        }

    paths = PathsConfig(
        pdf_path=_resolve_path(base_root, paths_raw.get("pdf_path", "data/Data-AI4I-Hackathon.pdf")),
        corpus_dir=_resolve_path(base_root, paths_raw.get("corpus_dir", "data/corpus/pages")),
        glossary_path=_resolve_path(base_root, paths_raw.get("glossary_path", "data/corpus/glossary.json")),
        formula_registry_path=_resolve_path(
            base_root, paths_raw.get("formula_registry_path", "data/corpus/formula_registry.json")
        ),
        page_images_dir=_resolve_path(base_root, paths_raw.get("page_images_dir", "data/page_images/full")),
        page_crops_dir=_resolve_path(base_root, paths_raw.get("page_crops_dir", "data/page_images/crops")),
        index_dir=_resolve_path(base_root, paths_raw.get("index_dir", "data/index")),
        calibration_path=_resolve_path(
            base_root, paths_raw.get("calibration_path", "models/qwen35-4b-port/calibration.json")
        ),
    )
    engine = EngineConfig(**engine_raw)
    retrieval = RetrievalConfig(**retrieval_raw)
    pipeline = PipelineConfig(fusion_weights=FusionWeights(**fusion_raw), **pipeline_raw)

    _apply_offline_env(engine.offline_only)
    return AppConfig(
        profile_name=str(raw.get("profile_name", config_path.stem)),
        variant=str(raw.get("variant", "C1")),
        paths=paths,
        engine=engine,
        retrieval=retrieval,
        pipeline=pipeline,
    )
