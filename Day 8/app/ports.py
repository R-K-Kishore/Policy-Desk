"""Small interfaces (ports) for AI models and embedders."""

from typing import Protocol

from app.domain import Completion


class ChatModel(Protocol):
    """Text generation port; offline, Gemini, and OpenAI-style models implement this."""

    name: str

    def complete(self, system: str, user: str) -> Completion: ...


class Embedder(Protocol):
    """Vector embedding port; hashing and semantic embedders implement this."""

    name: str
    min_similarity: float

    def embed(self, texts: list[str], kind: str) -> list[list[float]]: ...
