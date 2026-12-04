import tempfile
import unittest
from pathlib import Path

from knowledge_base import KnowledgeBase, cosine_similarity, split_into_chunks


class ChunkingTests(unittest.TestCase):
    def test_chunks_respect_size_and_preserve_words(self):
        text = " ".join(f"word{i}" for i in range(120))
        chunks = split_into_chunks(text, max_chars=80, overlap=15)

        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(len(chunk) <= 80 for chunk in chunks))
        self.assertEqual(" ".join(chunks[0].split()), chunks[0])
        self.assertTrue(chunks[0].split()[-1] in chunks[1].split())

    def test_invalid_chunk_settings_are_rejected(self):
        with self.assertRaises(ValueError):
            split_into_chunks("content", max_chars=10, overlap=10)


class KnowledgeBaseTests(unittest.TestCase):
    def test_add_and_search_chunks(self):
        with tempfile.TemporaryDirectory() as directory:
            database = KnowledgeBase(Path(directory) / "knowledge.sqlite3")

            def fake_embed(texts):
                return [[1.0, 0.0] if "technology" in text else [0.0, 1.0] for text in texts]

            count = database.add_document(
                "guide.pdf",
                [(2, "technology and manufacturing"), (3, "other topic")],
                fake_embed,
            )
            results = database.search([1.0, 0.0], limit=1)

            self.assertEqual(count, 2)
            self.assertEqual(database.document_count(), 1)
            self.assertEqual(database.chunk_count(), 2)
            self.assertEqual(results[0]["page"], 2)
            self.assertEqual(results[0]["source"], "guide.pdf")

    def test_reindexing_replaces_existing_document(self):
        with tempfile.TemporaryDirectory() as directory:
            database = KnowledgeBase(Path(directory) / "knowledge.sqlite3")
            embed = lambda texts: [[1.0] for _ in texts]

            database.add_document("guide.pdf", [(1, "old content")], embed)
            database.add_document("guide.pdf", [(4, "replacement content")], embed)

            self.assertEqual(database.chunk_count(), 1)
            self.assertEqual(database.search([1.0])[0]["page"], 4)

    def test_cosine_similarity_handles_zero_vectors(self):
        self.assertEqual(cosine_similarity([0.0], [1.0]), 0.0)
        self.assertAlmostEqual(cosine_similarity([1.0, 0.0], [1.0, 1.0]), 2**-0.5)


if __name__ == "__main__":
    unittest.main()
