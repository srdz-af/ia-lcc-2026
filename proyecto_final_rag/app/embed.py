from __future__ import annotations

from google import genai
from google.genai import types

from .config import Settings


class GoogleEmbedder:
    """Usa el mismo modelo de Google AI para documentos y preguntas."""

    def __init__(self, settings: Settings):
        if not settings.google_configured:
            raise RuntimeError("GOOGLE_API_KEY no está configurada")
        self.settings = settings
        self.client = genai.Client(api_key=settings.google_api_key)

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        response = self.client.models.embed_content(
            model=self.settings.embedding_model,
            contents=texts,
            config=types.EmbedContentConfig(task_type="RETRIEVAL_DOCUMENT"),
        )
        return [list(item.values) for item in response.embeddings]

    def embed_query(self, text: str) -> list[float]:
        response = self.client.models.embed_content(
            model=self.settings.embedding_model,
            contents=text,
            config=types.EmbedContentConfig(task_type="RETRIEVAL_QUERY"),
        )
        return list(response.embeddings[0].values)
