import contextlib
import json
import math
import sqlite3
from pathlib import Path
from typing import Callable, Iterator, Sequence


def split_into_chunks(text: str, max_chars: int = 1400, overlap: int = 200) -> list[str]:
    if max_chars <= 0 or overlap < 0 or overlap >= max_chars:
        raise ValueError("Require max_chars > overlap >= 0.")

    words = text.split()
    chunks: list[str] = []
    current: list[str] = []
    current_length = 0

    for word in words:
        additional_length = len(word) + (1 if current else 0)
        if current and current_length + additional_length > max_chars:
            chunks.append(" ".join(current))
            while current and current_length > overlap:
                removed = current.pop(0)
                current_length -= len(removed) + (1 if current else 0)
            current_length = len(" ".join(current))

        current.append(word)
        current_length += len(word) + (1 if len(current) > 1 else 0)

    if current:
        chunks.append(" ".join(current))
    return chunks


def cosine_similarity(left: Sequence[float], right: Sequence[float]) -> float:
    if len(left) != len(right):
        raise ValueError("Embedding dimensions do not match.")
    left_norm = math.sqrt(sum(value * value for value in left))
    right_norm = math.sqrt(sum(value * value for value in right))
    if left_norm == 0 or right_norm == 0:
        return 0.0
    return sum(a * b for a, b in zip(left, right)) / (left_norm * right_norm)


class KnowledgeBase:
    def __init__(self, database_path: str | Path):
        self.database_path = Path(database_path)
        self.database_path.parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS chunks (
                    id INTEGER PRIMARY KEY,
                    source TEXT NOT NULL,
                    page INTEGER NOT NULL,
                    text TEXT NOT NULL,
                    embedding TEXT NOT NULL
                )
                """
            )
            connection.execute(
                "CREATE INDEX IF NOT EXISTS idx_chunks_source ON chunks(source)"
            )

    @contextlib.contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(self.database_path)
        try:
            with connection:
                yield connection
        finally:
            connection.close()

    def add_document(
        self,
        source: str,
        pages: Sequence[tuple[int, str]],
        embed: Callable[[Sequence[str]], Sequence[Sequence[float]]],
    ) -> int:
        records: list[tuple[str, int, str, list[float]]] = []
        for page_number, text in pages:
            for chunk in split_into_chunks(text):
                records.append((source, page_number, chunk, []))

        if not records:
            raise ValueError("No readable text was found in the PDF.")

        vectors = embed([record[2] for record in records])
        if len(vectors) != len(records):
            raise ValueError("Embedding service returned an unexpected number of vectors.")

        with self._connect() as connection:
            connection.execute("DELETE FROM chunks WHERE source = ?", (source,))
            connection.executemany(
                "INSERT INTO chunks (source, page, text, embedding) VALUES (?, ?, ?, ?)",
                [
                    (source, page, text, json.dumps(vector))
                    for (source, page, text, _), vector in zip(records, vectors)
                ],
            )
        return len(records)

    def search(self, query_embedding: Sequence[float], limit: int = 5) -> list[dict]:
        if limit <= 0:
            raise ValueError("Search limit must be positive.")
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT source, page, text, embedding FROM chunks"
            ).fetchall()
        ranked = [
            {
                "source": source,
                "page": page,
                "text": text,
                "score": cosine_similarity(query_embedding, json.loads(embedding)),
            }
            for source, page, text, embedding in rows
        ]
        return sorted(ranked, key=lambda item: item["score"], reverse=True)[:limit]

    def document_count(self) -> int:
        with self._connect() as connection:
            return connection.execute(
                "SELECT COUNT(DISTINCT source) FROM chunks"
            ).fetchone()[0]

    def chunk_count(self) -> int:
        with self._connect() as connection:
            return connection.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
