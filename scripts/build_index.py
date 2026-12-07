#!/usr/bin/env python3
"""Build pre-computed offline Hybrid Index (SQLite FTS5 + BGE-M3 Dense/Sparse + FAISS)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.chunking import load_markdown_corpus
from src.config import load_config
from src.retrieval import BGEM3Embedder, HybridKnowledgeIndex


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build offline Parent-Child Hybrid Knowledge Index.")
    parser.add_argument("--profile", default=None, help="Profile name or path (dev_local | comp_16gb | comp_24gb)")
    parser.add_argument("--corpus-dir", type=Path, default=None, help="Override Markdown pages directory")
    parser.add_argument("--index-dir", type=Path, default=None, help="Override output index directory")
    parser.add_argument("--bm25-only", action="store_true", help="Build SQLite FTS5 only (no BGE-M3 embedding needed)")
    parser.add_argument("--batch-size", type=int, default=16)
    args = parser.parse_args(argv)

    cfg = load_config(args.profile)
    corpus_dir = args.corpus_dir or cfg.paths.corpus_dir
    index_dir = args.index_dir or cfg.paths.index_dir

    parents, children = load_markdown_corpus(
        corpus_dir,
        source_name=cfg.paths.pdf_path.name,
        page_images_dir=cfg.paths.page_images_dir,
        child_max_tokens=cfg.retrieval.child_max_tokens,
        child_overlap_tokens=cfg.retrieval.child_overlap_tokens,
    )
    if not children:
        print(
            f"ERROR: No Markdown pages found in {corpus_dir}. "
            "Run scripts/ocr_pages.py or place page_XXX.md files there first.",
            file=sys.stderr,
        )
        return 1

    print(f"Loaded {len(parents)} parent chunk(s) and {len(children)} child chunk(s) from {corpus_dir}.")

    dense_vecs = None
    sparse_weights = None
    if not args.bm25_only:
        print(f"Encoding child chunks with {cfg.retrieval.embed_model_id} on {cfg.retrieval.embed_device}...")
        embedder = BGEM3Embedder(cfg.retrieval.embed_model_id, device=cfg.retrieval.embed_device)
        dense_vecs, sparse_weights = embedder.embed_both([c.text for c in children], batch_size=args.batch_size)
        print(f"Encoded dense matrix shape={dense_vecs.shape}, sparse entries={len(sparse_weights)}.")

    index = HybridKnowledgeIndex(index_dir)
    index.build(parents, children, dense_vectors=dense_vecs, sparse_weights=sparse_weights)
    print(f"Index ready at {index_dir}: {index.stats()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
