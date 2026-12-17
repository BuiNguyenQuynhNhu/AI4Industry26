#!/usr/bin/env python3
"""Single-entrypoint runner for AI4Industry Challenge 2026 (Kaggle / Colab / Docker / Local).

Each heavy stage runs in its own subprocess so GPU VRAM is fully reclaimed between stages
(critical on 16 GB T4 / P100 GPUs).

Examples:
    # Full 1-command pipeline on Kaggle / Colab:
    python main.py all --install-gpu

    # Quick smoke test on first 20 pages:
    python main.py all --end-page 20 --skip align

    # Run individual stages:
    python main.py extract
    python main.py probe --preset 4b
    python main.py download
    python main.py ocr --start-page 1 --end-page 271
    python main.py index
    python main.py align --val-jsonl eval/val_cal.jsonl
    python main.py verify
    python main.py eval --ablation
    python main.py ask "Chuẩn mạng nào dùng cấu trúc hình sao và cáp xoắn cặp? a) 10BASE-T b) 10BASE2 c) 10BASE5 d) Token Ring"
    python main.py ui
"""

from __future__ import annotations

import argparse
import os
import shlex
import subprocess
import sys
import time
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent


def detect_gpu_vram_mb() -> tuple[str, int]:
    try:
        out = subprocess.check_output(
            ["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"],
            text=True,
            stderr=subprocess.DEVNULL,
            timeout=5,
        ).strip()
        if out:
            first = out.splitlines()[0]
            name, mem = [part.strip() for part in first.rsplit(",", 1)]
            return name, int(float(mem))
    except Exception:
        pass
    return "CPU (no nvidia-smi)", 0


def resolve_profile(explicit: str | None) -> tuple[str, str, int]:
    gpu_name, vram_mb = detect_gpu_vram_mb()
    if explicit and explicit.strip().lower() != "auto":
        return explicit, gpu_name, vram_mb
    env_profile = os.getenv("AI4I_PROFILE", "").strip()
    if env_profile and env_profile.lower() != "auto":
        return env_profile, gpu_name, vram_mb
    if vram_mb >= 40_000:
        return "comp_l40", gpu_name, vram_mb
    if vram_mb >= 22_000:
        return "comp_24gb", gpu_name, vram_mb
    if vram_mb >= 10_000:
        return "comp_16gb", gpu_name, vram_mb
    return "dev_local", gpu_name, vram_mb


def run_step(
    title: str,
    cmd: list[str],
    *,
    env_overrides: dict[str, str] | None = None,
    dry_run: bool = False,
    allow_fail: bool = False,
) -> int:
    printable = " ".join(shlex.quote(str(c)) for c in cmd)
    print(f"\n{'=' * 72}\n[{title}]\n$ {printable}\n{'=' * 72}", flush=True)
    if dry_run:
        return 0
    env = os.environ.copy()
    if env_overrides:
        env.update(env_overrides)
    t0 = time.perf_counter()
    proc = subprocess.run(cmd, cwd=str(REPO_ROOT), env=env, check=False)
    elapsed = time.perf_counter() - t0
    print(f"--> [{title}] finished with code={proc.returncode} in {elapsed:.1f}s", flush=True)
    if proc.returncode != 0 and not allow_fail:
        raise SystemExit(proc.returncode)
    return proc.returncode


def download_snapshots(
    profile: str,
    *,
    include_reranker: bool = True,
    dry_run: bool = False,
) -> None:
    targets: dict[str, str] = {}
    if profile == "dev_local":
        targets["Qwen/Qwen3.5-0.8B"] = "models/Qwen3.5-0.8B"
    else:
        targets["Qwen/Qwen3.5-4B"] = "models/Qwen3.5-4B"
    targets["BAAI/bge-m3"] = "models/bge-m3"
    if include_reranker and profile != "dev_local":
        targets["BAAI/bge-reranker-v2-m3"] = "models/bge-reranker-v2-m3"

    print(f"\n{'=' * 72}\n[DOWNLOAD OFFLINE MODEL SNAPSHOTS ({profile})]\n{'=' * 72}", flush=True)
    for repo_id, local_dir in targets.items():
        print(f"  - {repo_id} -> {local_dir}", flush=True)
    if dry_run:
        return

    try:
        from huggingface_hub import snapshot_download
    except ImportError:
        run_step("Install huggingface_hub", [sys.executable, "-m", "pip", "install", "-q", "huggingface_hub"])
        from huggingface_hub import snapshot_download

    for repo_id, local_dir in targets.items():
        dest = REPO_ROOT / local_dir
        dest.mkdir(parents=True, exist_ok=True)
        print(f"\nDownloading {repo_id} -> {dest} ...", flush=True)
        snapshot_download(repo_id=repo_id, local_dir=str(dest))
    print("All requested offline model snapshots are ready.", flush=True)


def export_artifacts_zip(zip_path: Path, *, dry_run: bool = False) -> None:
    include_dirs = [
        REPO_ROOT / "data" / "corpus",
        REPO_ROOT / "data" / "index",
        REPO_ROOT / "models" / "qwen35-4b-port",
        REPO_ROOT / "eval" / "outputs",
    ]
    print(f"\n{'=' * 72}\n[EXPORT ARTIFACTS ZIP -> {zip_path}]\n{'=' * 72}", flush=True)
    if dry_run:
        return
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    file_count = 0
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for folder in include_dirs:
            if not folder.is_dir():
                continue
            for file_path in folder.rglob("*"):
                if file_path.is_file():
                    zf.write(file_path, arcname=str(file_path.relative_to(REPO_ROOT)))
                    file_count += 1
    size_mb = zip_path.stat().st_size / (1024 * 1024)
    print(f"Exported {file_count} file(s) to {zip_path} ({size_mb:.2f} MB).", flush=True)


def _cmd_setup(args: argparse.Namespace, profile: str, gpu_name: str, vram_mb: int) -> int:
    print(f"Python  : {sys.version.split()[0]}")
    print(f"GPU     : {gpu_name} ({vram_mb} MiB)")
    print(f"Profile : {profile}")
    if sys.version_info >= (3, 14):
        print(
            "WARNING : Python 3.14+ detected. The pinned GPU wheels (torch==2.6.0+cu126 / torchvision==0.21.0+cu126) "
            "support Python 3.10-3.13 only. Python 3.12 is recommended (used by Kaggle, Colab, and Dockerfile)."
        )
    elif sys.version_info >= (3, 13):
        print(
            "WARNING : Python 3.13 detected. GPU wheels exist for this version, but Python 3.11 or 3.12 is the "
            "tested combination (used by Kaggle, Colab, and Dockerfile)."
        )
    if args.install_gpu:
        if sys.version_info >= (3, 14):
            print(
                "ERROR   : --install-gpu requires Python 3.10-3.13 because torch==2.6.0+cu126 has no cp314 wheel. "
                "Re-run with Python 3.12 (e.g. Docker: image nhu9889/ai4industry) or pass `--skip setup` if the "
                "dependencies are already managed elsewhere.",
                flush=True,
            )
            raise SystemExit(1)
        run_step(
            "Install GPU requirements",
            [sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-gpu.txt", "huggingface_hub"],
            dry_run=args.dry_run,
        )
    elif args.install_core:
        run_step(
            "Install core requirements",
            [sys.executable, "-m", "pip", "install", "-q", "-r", "requirements.txt"],
            dry_run=args.dry_run,
        )
    return 0


def _cmd_extract(args: argparse.Namespace) -> int:
    cmd = [
        sys.executable,
        "scripts/extract_scan_images.py",
        "--pdf",
        str(args.pdf),
        "--out-dir",
        str(args.out_dir),
        "--max-side",
        str(args.max_side),
    ]
    if args.pages:
        cmd += ["--pages", args.pages]
    if args.raw_dir:
        cmd += ["--raw-dir", str(args.raw_dir)]
    if args.overwrite:
        cmd.append("--overwrite")
    return run_step("Extract deskewed CropBox scan images", cmd, dry_run=args.dry_run)


def _cmd_probe(args: argparse.Namespace, profile: str, *, allow_fail: bool = False) -> int:
    preset = args.preset or ("0.8b" if profile == "dev_local" else "4b")
    cmd = [
        sys.executable,
        "scripts/probe_vegau.py",
        "--preset",
        preset,
        "--out-json",
        str(args.out_json),
    ]
    sample_img = Path(args.sample_image)
    if args.dry_run or (REPO_ROOT / sample_img).is_file() or sample_img.is_file():
        cmd += ["--sample-image", str(sample_img)]
    return run_step("Go/No-Go Probe (Laya 0.5 vega-U + Qwen3.5)", cmd, dry_run=args.dry_run, allow_fail=allow_fail)


def _cmd_ocr(args: argparse.Namespace, profile: str) -> int:
    local_4b = REPO_ROOT / "models" / "Qwen3.5-4B"
    local_08b = REPO_ROOT / "models" / "Qwen3.5-0.8B"
    default_model = (
        str(local_08b if local_08b.is_dir() else "Qwen/Qwen3.5-0.8B")
        if profile == "dev_local"
        else str(local_4b if local_4b.is_dir() else "Qwen/Qwen3.5-4B")
    )
    quant = args.quantization or ("none" if profile in {"comp_24gb", "dev_local"} else "4bit")
    cmd = [
        sys.executable,
        "scripts/ocr_pages.py",
        "--engine",
        args.engine,
        "--model-id",
        args.model_id or default_model,
        "--quantization",
        quant,
        "--start-page",
        str(args.start_page),
        "--end-page",
        str(args.end_page),
    ]
    if args.overwrite:
        cmd.append("--overwrite")
    return run_step(f"OCR pages {args.start_page}..{args.end_page} ({args.engine})", cmd, dry_run=args.dry_run)


def _cmd_index(args: argparse.Namespace, profile: str) -> int:
    cmd = [
        sys.executable,
        "scripts/build_index.py",
        "--profile",
        profile,
        "--batch-size",
        str(args.batch_size),
    ]
    if args.bm25_only:
        cmd.append("--bm25-only")
    return run_step("Build Hybrid Index (FTS5 + BGE-M3 + FAISS)", cmd, dry_run=args.dry_run)


def _cmd_align(args: argparse.Namespace, profile: str) -> int:
    cmd = [
        sys.executable,
        "scripts/attach_and_calibrate.py",
        "--profile",
        profile,
        "--alpha",
        str(args.alpha),
        "--max-texts",
        str(args.max_texts),
    ]
    if args.skip_attach:
        cmd.append("--skip-attach")
    if args.val_jsonl and (args.dry_run or Path(args.val_jsonl).is_file() or (REPO_ROOT / args.val_jsonl).is_file()):
        cmd += ["--val-jsonl", str(args.val_jsonl)]
    return run_step("Align (vegaml.attach) & Calibrate (Temp + Conformal)", cmd, dry_run=args.dry_run)


def _cmd_verify(args: argparse.Namespace, profile: str, env_overrides: dict[str, str] | None = None) -> int:
    cmd = [sys.executable, "scripts/verify_compliance.py", "--profile", profile]
    if args.static_only:
        cmd.append("--static-only")
    env = {"HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1", **(env_overrides or {})}
    return run_step("Verify <= 7B Unique Parameter Compliance (Offline)", cmd, env_overrides=env, dry_run=args.dry_run)


def _cmd_eval(args: argparse.Namespace, profile: str, env_overrides: dict[str, str] | None = None) -> int:
    gold = REPO_ROOT / "eval" / "gold_test.jsonl"
    dataset = str(args.dataset or (gold if gold.is_file() else "eval/sample_questions.jsonl"))
    base = [sys.executable, "eval/run_eval.py", "--profile", profile, "--dataset", dataset]
    if args.mock:
        base.append("--mock")
    if args.no_dense:
        base.append("--no-dense")
    env = {"HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1", **(env_overrides or {})}

    if args.ablation:
        runs = [
            ("Eval Full (accuracy)", base + ["--mode", "accuracy", "--out-json", "eval/outputs/eval_full.json"]),
            ("Eval No-Visual", base + ["--disable-visual", "--out-json", "eval/outputs/eval_no_visual.json"]),
            ("Eval No-CRAG", base + ["--disable-crag", "--out-json", "eval/outputs/eval_no_crag.json"]),
            ("Eval Fast-Path", base + ["--mode", "fast", "--out-json", "eval/outputs/eval_fast_mode.json"]),
        ]
        for label, cmd in runs:
            run_step(label, cmd, env_overrides=env, dry_run=args.dry_run)
        return 0

    cmd = list(base)
    if args.mode:
        cmd += ["--mode", args.mode]
    if args.out_json:
        cmd += ["--out-json", str(args.out_json)]
    return run_step("Evaluate Benchmark", cmd, env_overrides=env, dry_run=args.dry_run)


def _cmd_ask(args: argparse.Namespace, profile: str) -> int:
    if args.interactive or not args.question:
        print(f"Interactive mode (profile={profile}, mock={args.mock}). Nhập rỗng hoặc Ctrl+C để thoát.")
        print("Dán câu hỏi + các phương án, kết thúc mỗi câu bằng 1 dòng chứa `---`.")
        while True:
            lines: list[str] = []
            try:
                while True:
                    line = input()
                    if line.strip() == "---":
                        break
                    lines.append(line)
            except (EOFError, KeyboardInterrupt):
                print("\nThoát.")
                return 0
            text = "\n".join(lines).strip()
            if not text:
                continue
            cmd = [sys.executable, "cli_infer.py", "--profile", profile, "--question", text]
            if args.mode:
                cmd += ["--mode", args.mode]
            if args.format_hint:
                cmd += ["--format", args.format_hint]
            if args.mock:
                cmd += ["--mock", "--no-dense"]
            elif args.no_dense:
                cmd.append("--no-dense")
            if args.show_trace:
                cmd.append("--show-trace")
            run_step("Ask Question", cmd, dry_run=args.dry_run, allow_fail=True)

    cmd = [sys.executable, "cli_infer.py", "--profile", profile, "--question", args.question]
    if args.mode:
        cmd += ["--mode", args.mode]
    if args.format_hint:
        cmd += ["--format", args.format_hint]
    if args.mock:
        cmd += ["--mock", "--no-dense"]
    elif args.no_dense:
        cmd.append("--no-dense")
    if args.show_trace:
        cmd.append("--show-trace")
    return run_step("Ask Question", cmd, dry_run=args.dry_run)


def _cmd_batch(args: argparse.Namespace, profile: str) -> int:
    cmd = [
        sys.executable,
        "cli_infer.py",
        "--profile",
        profile,
        "--input-jsonl",
        str(args.input_jsonl),
        "--output-jsonl",
        str(args.output_jsonl),
    ]
    if args.mode:
        cmd += ["--mode", args.mode]
    if args.mock:
        cmd += ["--mock", "--no-dense"]
    elif args.no_dense:
        cmd.append("--no-dense")
    if args.show_trace:
        cmd.append("--show-trace")
    return run_step("Batch Inference", cmd, dry_run=args.dry_run)


def _cmd_ui(args: argparse.Namespace, profile: str) -> int:
    cmd = [
        sys.executable,
        "-m",
        "streamlit",
        "run",
        "app.py",
        "--server.address",
        args.host,
        "--server.port",
        str(args.port),
        "--server.headless",
        "true",
    ]
    return run_step("Launch Streamlit Competition UI", cmd, env_overrides={"AI4I_PROFILE": profile}, dry_run=args.dry_run)


def _cmd_all(args: argparse.Namespace, profile: str, gpu_name: str, vram_mb: int) -> int:
    skipped = {s.strip().lower() for s in (args.skip or "").split(",") if s.strip()}
    valid_stages = {"setup", "extract", "probe", "download", "ocr", "index", "align", "verify", "eval"}
    unknown = skipped - valid_stages
    if unknown:
        raise SystemExit(f"Unknown stage name(s) in --skip: {sorted(unknown)}. Valid: {sorted(valid_stages)}")

    print(f"Starting end-to-end pipeline | GPU={gpu_name} ({vram_mb} MiB) | profile={profile} | skip={sorted(skipped)}")

    if args.install_gpu and "setup" not in skipped:
        _cmd_setup(argparse.Namespace(install_gpu=True, install_core=False, dry_run=args.dry_run), profile, gpu_name, vram_mb)

    if "extract" not in skipped:
        _cmd_extract(
            argparse.Namespace(
                pdf="data/Data-AI4I-Hackathon.pdf",
                out_dir="data/page_images/full",
                max_side=1280,
                pages=args.pages,
                raw_dir=None,
                overwrite=False,
                dry_run=args.dry_run,
            )
        )

    if "probe" not in skipped:
        _cmd_probe(
            argparse.Namespace(
                preset=args.preset,
                sample_image="data/page_images/full/page_010.png",
                out_json="eval/outputs/probe_vegau_report.json",
                dry_run=args.dry_run,
            ),
            profile,
        )

    if "download" not in skipped:
        download_snapshots(
            profile,
            include_reranker=not args.no_reranker,
            dry_run=args.dry_run,
        )

    if "ocr" not in skipped:
        _cmd_ocr(
            argparse.Namespace(
                engine=args.ocr_engine,
                model_id=None,
                quantization=None,
                start_page=args.start_page,
                end_page=args.end_page,
                overwrite=False,
                dry_run=args.dry_run,
            ),
            profile,
        )

    if "index" not in skipped:
        _cmd_index(
            argparse.Namespace(batch_size=args.batch_size, bm25_only=args.bm25_only, dry_run=args.dry_run),
            profile,
        )

    if "align" not in skipped:
        _cmd_align(
            argparse.Namespace(
                alpha=0.05,
                max_texts=2000,
                skip_attach=False,
                val_jsonl=args.val_jsonl,
                dry_run=args.dry_run,
            ),
            profile,
        )

    if "verify" not in skipped:
        _cmd_verify(
            argparse.Namespace(static_only=False, dry_run=args.dry_run),
            profile,
        )

    if "eval" not in skipped:
        _cmd_eval(
            argparse.Namespace(
                dataset=args.dataset,
                ablation=args.ablation,
                mode=None,
                mock=False,
                no_dense=args.bm25_only,
                out_json="eval/outputs/eval_summary.json",
                dry_run=args.dry_run,
            ),
            profile,
        )

    if args.export_zip:
        export_artifacts_zip(Path(args.export_zip), dry_run=args.dry_run)

    print("\nALL DONE!", flush=True)
    return 0


def build_parser() -> argparse.ArgumentParser:
    # Accept --profile and --dry-run either before or after the subcommand.
    shared = argparse.ArgumentParser(add_help=False)
    shared.add_argument(
        "--profile",
        default=argparse.SUPPRESS,
        help="Override profile (dev_local | comp_16gb | comp_24gb | path.yaml). Auto-detected from GPU VRAM if omitted.",
    )
    shared.add_argument(
        "--dry-run",
        action="store_true",
        default=argparse.SUPPRESS,
        help="Print commands without executing them",
    )

    parser = argparse.ArgumentParser(
        prog="main.py",
        description="AI4Industry 2026 — Unified RAG + Laya 0.5 (vega-U) + Qwen/Qwen3.5-4B Runner",
        parents=[shared],
    )
    parser.set_defaults(profile=None, dry_run=False)

    sub = parser.add_subparsers(dest="command", required=True)

    p_setup = sub.add_parser("setup", parents=[shared], help="Inspect Python/GPU and optionally install requirements")
    p_setup.add_argument("--install-gpu", action="store_true", help="pip install -r requirements-gpu.txt")
    p_setup.add_argument("--install-core", action="store_true", help="pip install -r requirements.txt")

    p_ext = sub.add_parser("extract", parents=[shared], help="Extract deskewed, CropBox-trimmed PNGs from PDF")
    p_ext.add_argument("--pdf", default="data/Data-AI4I-Hackathon.pdf")
    p_ext.add_argument("--out-dir", default="data/page_images/full")
    p_ext.add_argument("--raw-dir", default=None)
    p_ext.add_argument("--max-side", type=int, default=1280)
    p_ext.add_argument("--pages", default=None, help="Subset e.g. '1-20'")
    p_ext.add_argument("--overwrite", action="store_true")

    p_probe = sub.add_parser("probe", parents=[shared], help="Run Day-2 Go/No-Go probe for Laya 0.5 (vega-U) + shared Qwen3.5")
    p_probe.add_argument("--preset", default=None, help="'4b' | '0.8b' | local port dir")
    p_probe.add_argument("--sample-image", default="data/page_images/full/page_010.png")
    p_probe.add_argument("--out-json", default="eval/outputs/probe_vegau_report.json")

    p_dl = sub.add_parser("download", parents=[shared], help="Download local offline model snapshots into models/")
    p_dl.add_argument("--no-reranker", action="store_true", help="Skip bge-reranker-v2-m3 (Variant C2 ~5.35B)")

    p_ocr = sub.add_parser("ocr", parents=[shared], help="Run resumable VLM/Tesseract OCR to data/corpus/pages/*.md")
    p_ocr.add_argument("--engine", choices=["qwen_vl", "tesseract"], default="qwen_vl")
    p_ocr.add_argument("--model-id", default=None)
    p_ocr.add_argument("--quantization", choices=["none", "4bit"], default=None)
    p_ocr.add_argument("--start-page", type=int, default=1)
    p_ocr.add_argument("--end-page", type=int, default=271)
    p_ocr.add_argument("--overwrite", action="store_true")

    p_idx = sub.add_parser("index", parents=[shared], help="Build offline Hybrid Index (SQLite FTS5 + BGE-M3 + FAISS)")
    p_idx.add_argument("--bm25-only", action="store_true")
    p_idx.add_argument("--batch-size", type=int, default=16)

    p_align = sub.add_parser("align", parents=[shared], help="Run vegaml.attach() domain alignment + Temp/Conformal calibration")
    p_align.add_argument("--val-jsonl", default="eval/val_cal.jsonl")
    p_align.add_argument("--alpha", type=float, default=0.05)
    p_align.add_argument("--max-texts", type=int, default=2000)
    p_align.add_argument("--skip-attach", action="store_true")

    p_ver = sub.add_parser("verify", parents=[shared], help="Verify <= 7B unique parameters under strict offline mode")
    p_ver.add_argument("--static-only", action="store_true")

    p_ask = sub.add_parser("ask", parents=[shared], help="Answer a single MCQ (or start interactive REPL)")
    p_ask.add_argument("question", nargs="?", default=None)
    p_ask.add_argument("--interactive", action="store_true")
    p_ask.add_argument("--mode", choices=["accuracy", "fast"], default=None)
    p_ask.add_argument("--format", dest="format_hint", choices=["SINGLE", "MULTI", "TRUE_FALSE"], default=None)
    p_ask.add_argument("--mock", action="store_true")
    p_ask.add_argument("--no-dense", action="store_true")
    p_ask.add_argument("--show-trace", action="store_true")

    p_batch = sub.add_parser("batch", parents=[shared], help="Run batch JSONL MCQ inference")
    p_batch.add_argument("--input-jsonl", required=True)
    p_batch.add_argument("--output-jsonl", default="eval/outputs/predictions.jsonl")
    p_batch.add_argument("--mode", choices=["accuracy", "fast"], default=None)
    p_batch.add_argument("--mock", action="store_true")
    p_batch.add_argument("--no-dense", action="store_true")
    p_batch.add_argument("--show-trace", action="store_true")

    p_eval = sub.add_parser("eval", parents=[shared], help="Run benchmark (and optional ablation suite)")
    p_eval.add_argument("--dataset", default=None)
    p_eval.add_argument("--mode", choices=["accuracy", "fast"], default=None)
    p_eval.add_argument("--ablation", action="store_true")
    p_eval.add_argument("--mock", action="store_true")
    p_eval.add_argument("--no-dense", action="store_true")
    p_eval.add_argument("--out-json", default="eval/outputs/eval_summary.json")

    p_ui = sub.add_parser("ui", parents=[shared], help="Launch Streamlit competition UI")
    p_ui.add_argument("--host", default="0.0.0.0")
    p_ui.add_argument("--port", type=int, default=8501)

    p_all = sub.add_parser("all", parents=[shared], help="Run full end-to-end offline pipeline (Kaggle / Colab / Server)")
    p_all.add_argument("--install-gpu", action="store_true", help="pip install -r requirements-gpu.txt before running")
    p_all.add_argument("--skip", default="", help="Comma-separated stages to skip (e.g. 'align,eval')")
    p_all.add_argument("--preset", default=None, help="Probe preset ('4b' | '0.8b')")
    p_all.add_argument("--no-reranker", action="store_true", help="Skip bge-reranker-v2-m3 (Variant C2)")
    p_all.add_argument("--pages", default=None, help="Optional page subset for extract")
    p_all.add_argument("--ocr-engine", choices=["qwen_vl", "tesseract"], default="qwen_vl")
    p_all.add_argument("--start-page", type=int, default=1)
    p_all.add_argument("--end-page", type=int, default=271)
    p_all.add_argument("--batch-size", type=int, default=16)
    p_all.add_argument("--bm25-only", action="store_true")
    p_all.add_argument("--val-jsonl", default="eval/val_cal.jsonl")
    p_all.add_argument("--dataset", default=None)
    p_all.add_argument("--ablation", action="store_true")
    p_all.add_argument("--export-zip", default=None, help="Optional output zip path for corpus/index/port/eval")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    profile, gpu_name, vram_mb = resolve_profile(args.profile)

    if args.command == "setup":
        return _cmd_setup(args, profile, gpu_name, vram_mb)
    if args.command == "extract":
        return _cmd_extract(args)
    if args.command == "probe":
        return _cmd_probe(args, profile)
    if args.command == "download":
        download_snapshots(
            profile,
            include_reranker=not args.no_reranker,
            dry_run=args.dry_run,
        )
        return 0
    if args.command == "ocr":
        return _cmd_ocr(args, profile)
    if args.command == "index":
        return _cmd_index(args, profile)
    if args.command == "align":
        return _cmd_align(args, profile)
    if args.command == "verify":
        return _cmd_verify(args, profile)
    if args.command == "ask":
        return _cmd_ask(args, profile)
    if args.command == "batch":
        return _cmd_batch(args, profile)
    if args.command == "eval":
        return _cmd_eval(args, profile)
    if args.command == "ui":
        return _cmd_ui(args, profile)
    if args.command == "all":
        return _cmd_all(args, profile, gpu_name, vram_mb)
    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
