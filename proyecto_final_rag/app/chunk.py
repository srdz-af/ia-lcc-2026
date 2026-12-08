from dataclasses import dataclass
import re


@dataclass(frozen=True)
class TextChunk:
    id: str
    source: str
    text: str
    position: int
    title: str = ""


def split_text(text: str, source: str, chunk_words: int = 300, overlap: int = 60) -> list[TextChunk]:
    if chunk_words <= overlap or overlap < 0:
        raise ValueError("chunk_words debe ser mayor que overlap >= 0")
    words = re.findall(r"\S+", text)
    chunks: list[TextChunk] = []
    step = chunk_words - overlap
    for position, start in enumerate(range(0, len(words), step)):
        content = " ".join(words[start : start + chunk_words]).strip()
        if not content:
            continue
        chunks.append(TextChunk(f"{source}:{position}", source, content, position))
        if start + chunk_words >= len(words):
            break
    return chunks
