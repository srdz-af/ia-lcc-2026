from __future__ import annotations

from typing import Any

import chromadb

from .chunk import TextChunk
from .config import Settings


class ChromaStore:
    def __init__(self, settings: Settings):
        settings.chroma_path.mkdir(parents=True, exist_ok=True)
        self.client = chromadb.PersistentClient(path=str(settings.chroma_path))
        self.collection = self.client.get_or_create_collection(
            name=settings.collection_name,
            metadata={"hnsw:space": "cosine"},
        )

    def add(self, chunks: list[TextChunk], embeddings: list[list[float]]) -> int:
        if not chunks:
            return 0
        self.collection.upsert(
            ids=[chunk.id for chunk in chunks],
            embeddings=embeddings,
            documents=[chunk.text for chunk in chunks],
            metadatas=[{"source": chunk.source, "position": chunk.position, "title": chunk.title} for chunk in chunks],
        )
        return len(chunks)

    def query(self, embedding: list[float], top_k: int) -> list[dict[str, Any]]:
        if self.collection.count() == 0:
            return []
        result = self.collection.query(query_embeddings=[embedding], n_results=min(top_k, self.collection.count()))
        rows = []
        for index, chunk_id in enumerate(result["ids"][0]):
            distance = float(result["distances"][0][index])
            metadata = result["metadatas"][0][index]
            rows.append({
                "id": chunk_id,
                "source": metadata.get("source", "desconocido"),
                "title": metadata.get("title", ""),
                "text": result["documents"][0][index],
                "score": max(0.0, 1.0 - distance),
            })
        return rows

    def count(self) -> int:
        return self.collection.count()
