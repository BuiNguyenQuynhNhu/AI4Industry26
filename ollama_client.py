import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from typing import Sequence


class OllamaError(RuntimeError):
    pass


class OllamaClient:
    def __init__(self):
        self.base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
        self.chat_model = os.getenv("OLLAMA_CHAT_MODEL", "qwen2.5:7b")
        self.embedding_model = os.getenv("OLLAMA_EMBED_MODEL", "nomic-embed-text")

    def _request(self, endpoint: str, payload: dict | None = None) -> dict:
        url = f"{self.base_url}{endpoint}"
        request = Request(url, method="GET" if payload is None else "POST")
        if payload is not None:
            request.add_header("Content-Type", "application/json")
            request.data = json.dumps(payload).encode("utf-8")
        try:
            with urlopen(request, timeout=180) as response:
                return json.loads(response.read().decode("utf-8"))
        except HTTPError as error:
            detail = error.read().decode("utf-8", errors="replace")
            raise OllamaError(f"Ollama returned HTTP {error.code}: {detail}") from error
        except (URLError, TimeoutError) as error:
            raise OllamaError(
                f"Cannot connect to Ollama at {self.base_url}. Start Ollama and try again."
            ) from error

    def installed_models(self) -> set[str]:
        response = self._request("/api/tags")
        return {model["name"] for model in response.get("models", [])}

    def embed(self, texts: Sequence[str]) -> list[list[float]]:
        if not texts:
            return []
        response = self._request(
            "/api/embed",
            {"model": self.embedding_model, "input": list(texts)},
        )
        embeddings = response.get("embeddings")
        if not isinstance(embeddings, list) or len(embeddings) != len(texts):
            raise OllamaError("Ollama returned an invalid embedding response.")
        return embeddings

    def answer(self, question: str, context: str) -> str:
        response = self._request(
            "/api/chat",
            {
                "model": self.chat_model,
                "stream": False,
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "You are a careful assistant answering questions from Vietnamese "
                            "technology documents. Use only the supplied context. If the context "
                            "does not support an answer, say so plainly instead of guessing. "
                            "For multiple-choice questions, identify the best option and briefly "
                            "explain why. Answer in the language of the question. Cite evidence "
                            "using the source references included in the context."
                        ),
                    },
                    {
                        "role": "user",
                        "content": f"Context:\n{context}\n\nQuestion:\n{question}",
                    },
                ],
            },
        )
        answer = response.get("message", {}).get("content", "").strip()
        if not answer:
            raise OllamaError("Ollama returned an empty answer.")
        return answer
