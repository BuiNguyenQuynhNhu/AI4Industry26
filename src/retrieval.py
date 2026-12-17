from __future__ import annotations

import contextlib
import json
import sqlite3
from pathlib import Path
from typing import Any, Iterator, Mapping, Protocol, Sequence

import numpy as np

from src.schemas import ChildChunk, FormulaEntry, ParentChunk, RetrievedChunk
from src.text_utils import (
    build_fts_query,
    expand_with_glossary,
    fold_vietnamese,
    normalize_technical_text,
    tokenize_for_fts,
)


class Embedder(Protocol):
    def embed_dense(self, texts: Sequence[str]) -> np.ndarray: ...

    def embed_sparse(self, texts: Sequence[str]) -> list[dict[str, float]] | None: ...


class Reranker(Protocol):
    def score_pairs(self, pairs: Sequence[tuple[str, str]]) -> list[float]: ...


class BGEM3Embedder:
    """Offline-capable BAAI/bge-m3 embedder returning Dense + Sparse lexical representations."""

    def __init__(
        self,
        model_id_or_path: str,
        device: str = "cuda",
        use_fp16: bool = True,
        batch_size: int = 16,
    ):
        from FlagEmbedding import BGEM3FlagModel  # lazy import for heavy GPU deps

        self.model_id = model_id_or_path
        self.device = device
        self.batch_size = max(1, int(batch_size))
        self.model = BGEM3FlagModel(
            model_id_or_path,
            use_fp16=(use_fp16 and device != "cpu"),
            device=device,
        )

    def embed_dense(self, texts: Sequence[str], batch_size: int | None = None) -> np.ndarray:
        if not texts:
            return np.zeros((0, 0), dtype=np.float32)
        out = self.model.encode(
            list(texts),
            batch_size=self.batch_size if batch_size is None else batch_size,
            return_dense=True,
            return_sparse=False,
            return_colbert_vecs=False,
        )
        return np.asarray(out["dense_vecs"], dtype=np.float32)

    def embed_sparse(self, texts: Sequence[str], batch_size: int | None = None) -> list[dict[str, float]]:
        if not texts:
            return []
        out = self.model.encode(
            list(texts),
            batch_size=self.batch_size if batch_size is None else batch_size,
            return_dense=False,
            return_sparse=True,
            return_colbert_vecs=False,
        )
        return [
            {str(k): float(v) for k, v in item.items() if float(v) > 0.05}
            for item in out["lexical_weights"]
        ]

    def embed_both(
        self,
        texts: Sequence[str],
        batch_size: int | None = None,
    ) -> tuple[np.ndarray, list[dict[str, float]]]:
        if not texts:
            return np.zeros((0, 0), dtype=np.float32), []
        out = self.model.encode(
            list(texts),
            batch_size=self.batch_size if batch_size is None else batch_size,
            return_dense=True,
            return_sparse=True,
            return_colbert_vecs=False,
        )
        dense = np.asarray(out["dense_vecs"], dtype=np.float32)
        sparse = [
            {str(k): float(v) for k, v in item.items() if float(v) > 0.05}
            for item in out["lexical_weights"]
        ]
        return dense, sparse

    def torch_module(self) -> Any:
        return getattr(self.model, "model", None)


class BGEReranker:
    """Offline-capable BAAI/bge-reranker-v2-m3 cross-encoder reranker."""

    def __init__(
        self,
        model_id_or_path: str,
        device: str = "cuda",
        use_fp16: bool = True,
        batch_size: int = 16,
    ):
        from FlagEmbedding import FlagReranker  # lazy import

        self.model_id = model_id_or_path
        self.device = device
        self.batch_size = max(1, int(batch_size))
        self.model = FlagReranker(
            model_id_or_path,
            use_fp16=(use_fp16 and device != "cpu"),
            devices=[device] if device else None,
        )

    def score_pairs(
        self,
        pairs: Sequence[tuple[str, str]],
        batch_size: int | None = None,
    ) -> list[float]:
        if not pairs:
            return []
        scores = self.model.compute_score(
            [[q, d] for q, d in pairs],
            batch_size=self.batch_size if batch_size is None else batch_size,
            normalize=True,
        )
        if isinstance(scores, (int, float)):
            return [float(scores)]
        return [float(s) for s in scores]

    def torch_module(self) -> Any:
        return getattr(self.model, "model", None)


class FormulaRegistry:
    """Deterministic industrial-networking formula lookup for CALCULATION questions."""

    def __init__(self, entries: Sequence[FormulaEntry] | None = None):
        self.entries = list(entries or [])

    @classmethod
    def load(cls, path: str | Path | None) -> FormulaRegistry:
        if not path:
            return cls([])
        target = Path(path)
        if not target.is_file():
            return cls([])
        raw = json.loads(target.read_text(encoding="utf-8"))
        entries = [
            FormulaEntry(
                id=str(item["id"]),
                protocol=str(item.get("protocol", "")),
                name=str(item.get("name", "")),
                keywords=list(item.get("keywords", [])),
                formula=str(item.get("formula", "")),
                variables=dict(item.get("variables", {})),
                pitfalls=list(item.get("pitfalls", [])),
                notes=str(item.get("notes", "")),
                page=item.get("page"),
            )
            for item in raw
        ]
        return cls(entries)

    def search(self, query: str, top_k: int = 3) -> list[FormulaEntry]:
        folded_q = fold_vietnamese(query).lower()
        q_tokens = set(tokenize_for_fts(query).split())
        scored: list[FormulaEntry] = []

        for entry in self.entries:
            score = 0.0
            for kw in entry.keywords:
                fkw = fold_vietnamese(kw).lower()
                if fkw in folded_q:
                    score += 2.0 + (1.0 if len(fkw) >= 6 else 0.0)
            proto_tokens = set(tokenize_for_fts(entry.protocol).split())
            score += 1.5 * len(q_tokens & proto_tokens)
            name_tokens = set(tokenize_for_fts(entry.name).split())
            score += 0.5 * len(q_tokens & name_tokens)
            if score > 0:
                scored.append(
                    FormulaEntry(
                        id=entry.id,
                        protocol=entry.protocol,
                        name=entry.name,
                        keywords=entry.keywords,
                        formula=entry.formula,
                        variables=entry.variables,
                        pitfalls=entry.pitfalls,
                        notes=entry.notes,
                        page=entry.page,
                        score=round(score, 3),
                    )
                )

        scored.sort(key=lambda item: item.score, reverse=True)
        return scored[:top_k]


def _l2_normalize(matrix: np.ndarray) -> np.ndarray:
    if matrix.size == 0:
        return matrix.astype(np.float32)
    arr = np.asarray(matrix, dtype=np.float32)
    if arr.ndim == 1:
        norm = float(np.linalg.norm(arr))
        return arr / norm if norm > 0 else arr
    norms = np.linalg.norm(arr, axis=1, keepdims=True)
    norms = np.where(norms == 0, 1.0, norms)
    return arr / norms


def _lexical_dot(left: Mapping[str, float], right: Mapping[str, float]) -> float:
    if len(left) > len(right):
        left, right = right, left
    return sum(weight * right[tok] for tok, weight in left.items() if tok in right)


class HybridKnowledgeIndex:
    """Pre-built offline hybrid store: SQLite FTS5 (BM25) + Dense (FAISS/NumPy) + BGE-M3 Sparse + RRF."""

    def __init__(self, index_dir: str | Path):
        self.index_dir = Path(index_dir)
        self.index_dir.mkdir(parents=True, exist_ok=True)
        self.db_path = self.index_dir / "knowledge.sqlite3"
        self.vectors_path = self.index_dir / "dense_vectors.npy"
        self.child_ids_path = self.index_dir / "child_ids.json"
        self.sparse_path = self.index_dir / "sparse_weights.json"
        self.faiss_path = self.index_dir / "faiss.index"

        self._vectors: np.ndarray | None = None
        self._child_ids: list[str] = []
        self._sparse_weights: list[dict[str, float]] = []
        self._faiss_index: Any = None
        self._ensure_schema()

    @contextlib.contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            with conn:
                yield conn
        finally:
            conn.close()

    def _ensure_schema(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS parents (
                    parent_id TEXT PRIMARY KEY,
                    source TEXT NOT NULL,
                    page INTEGER NOT NULL,
                    chapter TEXT NOT NULL,
                    section TEXT NOT NULL,
                    text TEXT NOT NULL,
                    has_table INTEGER NOT NULL DEFAULT 0,
                    has_figure INTEGER NOT NULL DEFAULT 0,
                    image_refs TEXT NOT NULL DEFAULT '[]',
                    table_ids TEXT NOT NULL DEFAULT '[]'
                );
                CREATE TABLE IF NOT EXISTS children (
                    child_id TEXT PRIMARY KEY,
                    parent_id TEXT NOT NULL,
                    source TEXT NOT NULL,
                    page INTEGER NOT NULL,
                    heading_prefix TEXT NOT NULL,
                    text TEXT NOT NULL,
                    fts_text TEXT NOT NULL,
                    chunk_kind TEXT NOT NULL DEFAULT 'text',
                    has_table INTEGER NOT NULL DEFAULT 0,
                    has_figure INTEGER NOT NULL DEFAULT 0,
                    image_refs TEXT NOT NULL DEFAULT '[]',
                    FOREIGN KEY (parent_id) REFERENCES parents(parent_id)
                );
                CREATE VIRTUAL TABLE IF NOT EXISTS children_fts USING fts5(
                    child_id UNINDEXED,
                    fts_text,
                    tokenize = 'unicode61 tokenchars ''_'''
                );
                CREATE INDEX IF NOT EXISTS idx_children_parent ON children(parent_id);
                CREATE INDEX IF NOT EXISTS idx_children_page ON children(page);
                """
            )

    def build(
        self,
        parents: Sequence[ParentChunk],
        children: Sequence[ChildChunk],
        *,
        dense_vectors: np.ndarray | None = None,
        sparse_weights: Sequence[dict[str, float]] | None = None,
    ) -> None:
        if not children:
            raise ValueError("Cannot build index from empty children sequence.")
        if dense_vectors is not None and len(dense_vectors) != len(children):
            raise ValueError("dense_vectors row count must match len(children).")
        if sparse_weights is not None and len(sparse_weights) != len(children):
            raise ValueError("sparse_weights length must match len(children).")

        with self._connect() as conn:
            conn.execute("DELETE FROM children_fts")
            conn.execute("DELETE FROM children")
            conn.execute("DELETE FROM parents")

            conn.executemany(
                """
                INSERT INTO parents (
                    parent_id, source, page, chapter, section, text,
                    has_table, has_figure, image_refs, table_ids
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    (
                        p.parent_id,
                        p.source,
                        p.page,
                        p.chapter,
                        p.section,
                        p.text,
                        int(p.has_table),
                        int(p.has_figure),
                        json.dumps(p.image_refs, ensure_ascii=False),
                        json.dumps(p.table_ids, ensure_ascii=False),
                    )
                    for p in parents
                ],
            )
            child_rows = []
            fts_rows = []
            for c in children:
                fts_text = tokenize_for_fts(c.text)
                child_rows.append(
                    (
                        c.child_id,
                        c.parent_id,
                        c.source,
                        c.page,
                        c.heading_prefix,
                        c.text,
                        fts_text,
                        c.chunk_kind,
                        int(c.has_table),
                        int(c.has_figure),
                        json.dumps(c.image_refs, ensure_ascii=False),
                    )
                )
                fts_rows.append((c.child_id, fts_text))

            conn.executemany(
                """
                INSERT INTO children (
                    child_id, parent_id, source, page, heading_prefix, text,
                    fts_text, chunk_kind, has_table, has_figure, image_refs
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                child_rows,
            )
            conn.executemany("INSERT INTO children_fts (child_id, fts_text) VALUES (?, ?)", fts_rows)

        child_ids = [c.child_id for c in children]
        self.child_ids_path.write_text(json.dumps(child_ids, ensure_ascii=False), encoding="utf-8")
        self._child_ids = child_ids

        if dense_vectors is not None and dense_vectors.size > 0:
            normed = _l2_normalize(dense_vectors)
            np.save(self.vectors_path, normed.astype(np.float16))
            self._vectors = normed.astype(np.float32)
            self._maybe_build_faiss(normed)
        else:
            if self.vectors_path.exists():
                self.vectors_path.unlink()
            if self.faiss_path.exists():
                self.faiss_path.unlink()
            self._vectors = None
            self._faiss_index = None

        if sparse_weights is not None:
            weights_list = list(sparse_weights)
            self.sparse_path.write_text(json.dumps(weights_list, ensure_ascii=False), encoding="utf-8")
            self._sparse_weights = weights_list
        else:
            if self.sparse_path.exists():
                self.sparse_path.unlink()
            self._sparse_weights = []

    def _maybe_build_faiss(self, normed_float32: np.ndarray) -> None:
        try:
            import faiss  # type: ignore

            dim = normed_float32.shape[1]
            index = faiss.IndexFlatIP(dim)
            index.add(np.ascontiguousarray(normed_float32, dtype=np.float32))
            faiss.write_index(index, str(self.faiss_path))
            self._faiss_index = index
        except ImportError:
            self._faiss_index = None

    def _load_memory_caches(self) -> None:
        if not self._child_ids and self.child_ids_path.is_file():
            self._child_ids = json.loads(self.child_ids_path.read_text(encoding="utf-8"))
        if self._vectors is None and self.vectors_path.is_file():
            self._vectors = np.load(self.vectors_path).astype(np.float32)
        if self._faiss_index is None and self.faiss_path.is_file():
            try:
                import faiss  # type: ignore

                self._faiss_index = faiss.read_index(str(self.faiss_path))
            except ImportError:
                self._faiss_index = None
        if not self._sparse_weights and self.sparse_path.is_file():
            self._sparse_weights = json.loads(self.sparse_path.read_text(encoding="utf-8"))

    def stats(self) -> dict[str, int | bool]:
        with self._connect() as conn:
            parents_count = conn.execute("SELECT COUNT(*) FROM parents").fetchone()[0]
            children_count = conn.execute("SELECT COUNT(*) FROM children").fetchone()[0]
            pages_count = conn.execute("SELECT COUNT(DISTINCT page) FROM parents").fetchone()[0]
        return {
            "parents": int(parents_count),
            "children": int(children_count),
            "pages": int(pages_count),
            "has_dense": self.vectors_path.is_file(),
            "has_sparse_lexical": self.sparse_path.is_file(),
            "has_faiss": self.faiss_path.is_file(),
        }

    def _search_bm25(self, query: str, top_k: int) -> list[str]:
        fts_query = build_fts_query(query)
        if not fts_query:
            return []
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT child_id
                FROM children_fts
                WHERE children_fts MATCH ?
                ORDER BY bm25(children_fts)
                LIMIT ?
                """,
                (fts_query, top_k),
            ).fetchall()
        return [str(row["child_id"]) for row in rows]

    def _search_dense(self, query_vec: np.ndarray, top_k: int) -> list[str]:
        self._load_memory_caches()
        if not self._child_ids or self._vectors is None or self._vectors.size == 0:
            return []
        q = _l2_normalize(np.asarray(query_vec, dtype=np.float32).reshape(-1))
        k = min(top_k, len(self._child_ids))
        if self._faiss_index is not None:
            _, indices = self._faiss_index.search(q.reshape(1, -1), k)
            return [self._child_ids[int(i)] for i in indices[0] if 0 <= int(i) < len(self._child_ids)]
        scores = self._vectors @ q
        top_idx = np.argsort(-scores)[:k]
        return [self._child_ids[int(i)] for i in top_idx]

    def _search_lexical(self, query_sparse: Mapping[str, float], top_k: int) -> list[str]:
        self._load_memory_caches()
        if not self._child_ids or not self._sparse_weights or not query_sparse:
            return []
        scored = [
            (_lexical_dot(query_sparse, doc_weights), cid)
            for cid, doc_weights in zip(self._child_ids, self._sparse_weights)
        ]
        scored = [item for item in scored if item[0] > 0.0]
        scored.sort(key=lambda item: item[0], reverse=True)
        return [cid for _, cid in scored[:top_k]]

    def _fetch_records(self, child_ids: Sequence[str]) -> dict[str, sqlite3.Row]:
        if not child_ids:
            return {}
        placeholders = ",".join("?" for _ in child_ids)
        with self._connect() as conn:
            rows = conn.execute(
                f"""
                SELECT
                    c.child_id, c.parent_id, c.source, c.page, c.heading_prefix,
                    c.text AS child_text, c.has_table AS c_table, c.has_figure AS c_figure,
                    c.image_refs AS c_images,
                    p.text AS parent_text, p.has_table AS p_table, p.has_figure AS p_figure,
                    p.image_refs AS p_images
                FROM children c
                JOIN parents p ON p.parent_id = c.parent_id
                WHERE c.child_id IN ({placeholders})
                """,
                list(child_ids),
            ).fetchall()
        return {str(row["child_id"]): row for row in rows}

    def search(
        self,
        query: str,
        *,
        embedder: Embedder | None = None,
        reranker: Reranker | None = None,
        glossary: Mapping[str, Any] | None = None,
        rrf_k: int = 60,
        sparse_top_k: int = 40,
        dense_top_k: int = 40,
        fused_top_k: int = 30,
        rerank_top_k: int = 10,
        max_parents: int = 5,
    ) -> list[RetrievedChunk]:
        cleaned = normalize_technical_text(query, glossary)
        expanded = expand_with_glossary(cleaned, glossary)

        bm25_ids = self._search_bm25(expanded, sparse_top_k)
        dense_ids: list[str] = []
        lexical_ids: list[str] = []

        if embedder is not None:
            if hasattr(embedder, "embed_both"):
                q_dense, q_sparse_list = embedder.embed_both([cleaned])  # type: ignore[attr-defined]
                if len(q_dense) > 0:
                    dense_ids = self._search_dense(q_dense[0], dense_top_k)
                if q_sparse_list:
                    lexical_ids = self._search_lexical(q_sparse_list[0], sparse_top_k)
            else:
                q_dense = embedder.embed_dense([cleaned])
                if len(q_dense) > 0:
                    dense_ids = self._search_dense(q_dense[0], dense_top_k)
                q_sparse_list = embedder.embed_sparse([cleaned])
                if q_sparse_list:
                    lexical_ids = self._search_lexical(q_sparse_list[0], sparse_top_k)

        bm25_ranks = {cid: rank for rank, cid in enumerate(bm25_ids, start=1)}
        dense_ranks = {cid: rank for rank, cid in enumerate(dense_ids, start=1)}
        lex_ranks = {cid: rank for rank, cid in enumerate(lexical_ids, start=1)}

        all_ids = set(bm25_ranks) | set(dense_ranks) | set(lex_ranks)
        if not all_ids:
            return []

        rrf_scores: dict[str, float] = {}
        for cid in all_ids:
            score = 0.0
            if cid in bm25_ranks:
                score += 1.0 / (rrf_k + bm25_ranks[cid])
            if cid in dense_ranks:
                score += 1.0 / (rrf_k + dense_ranks[cid])
            if cid in lex_ranks:
                score += 1.0 / (rrf_k + lex_ranks[cid])
            rrf_scores[cid] = score

        candidate_ids = sorted(
            all_ids,
            key=lambda cid: (rrf_scores[cid], -(bm25_ranks.get(cid, 10**9))),
            reverse=True,
        )[:fused_top_k]
        rows = self._fetch_records(candidate_ids)

        candidates: list[RetrievedChunk] = []
        for cid in candidate_ids:
            row = rows.get(cid)
            if row is None:
                continue
            imgs = list(
                dict.fromkeys(json.loads(row["c_images"]) + json.loads(row["p_images"]))
            )
            candidates.append(
                RetrievedChunk(
                    child_id=cid,
                    parent_id=str(row["parent_id"]),
                    source=str(row["source"]),
                    page=int(row["page"]),
                    heading_prefix=str(row["heading_prefix"]),
                    child_text=str(row["child_text"]),
                    parent_text=str(row["parent_text"]),
                    rrf_score=round(rrf_scores[cid], 6),
                    sparse_rank=bm25_ranks.get(cid),
                    dense_rank=dense_ranks.get(cid),
                    has_table=bool(row["c_table"] or row["p_table"]),
                    has_figure=bool(row["c_figure"] or row["p_figure"]),
                    image_refs=imgs,
                )
            )

        if reranker is not None and candidates:
            scores = reranker.score_pairs([(cleaned, item.child_text) for item in candidates])
            for item, score in zip(candidates, scores):
                item.rerank_score = float(score)
            candidates.sort(key=lambda item: item.rerank_score or 0.0, reverse=True)
            candidates = candidates[:rerank_top_k]

        # Deduplicate by parent_id while keeping top-ranked child evidence for each parent.
        deduped: list[RetrievedChunk] = []
        seen_parents: set[str] = set()
        for item in candidates:
            if item.parent_id in seen_parents:
                continue
            seen_parents.add(item.parent_id)
            deduped.append(item)
            if len(deduped) >= max_parents:
                break
        return deduped

    def search_per_option(
        self,
        question: str,
        options: Mapping[str, str],
        *,
        embedder: Embedder | None = None,
        reranker: Reranker | None = None,
        glossary: Mapping[str, Any] | None = None,
        max_parents_per_option: int = 2,
        total_max_parents: int = 6,
    ) -> list[RetrievedChunk]:
        """Retrieve targeted passages for every option (essential for Multi-Select & CRAG retry)."""
        merged: dict[str, RetrievedChunk] = {}
        for opt_text in options.values():
            hits = self.search(
                f"{question} {opt_text}",
                embedder=embedder,
                reranker=reranker,
                glossary=glossary,
                fused_top_k=15,
                rerank_top_k=6,
                max_parents=max_parents_per_option,
            )
            for hit in hits:
                prev = merged.get(hit.parent_id)
                key_new = hit.rerank_score if hit.rerank_score is not None else hit.rrf_score
                key_old = (
                    (prev.rerank_score if prev.rerank_score is not None else prev.rrf_score)
                    if prev
                    else -1.0
                )
                if prev is None or key_new > key_old:
                    merged[hit.parent_id] = hit
        ranked = sorted(
            merged.values(),
            key=lambda item: item.rerank_score if item.rerank_score is not None else item.rrf_score,
            reverse=True,
        )
        return ranked[:total_max_parents]
