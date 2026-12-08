from __future__ import annotations

import io
from typing import Annotated

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .chunk import split_text
from .config import settings
from .embed import GoogleEmbedder
from .generate import ABSTENTION, GeminiGenerator
from .store import ChromaStore

app = FastAPI(title="Sistema RAG del curso de IA", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501", "http://127.0.0.1:8501"],
    allow_methods=["*"],
    allow_headers=["*"],
)
store = ChromaStore(settings)


class QueryRequest(BaseModel):
    question: str = Field(min_length=1)
    top_k: int = Field(default=settings.top_k, ge=1, le=10)


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "google_configured": settings.google_configured, "chunks": store.count()}


@app.post("/ingest")
async def ingest(files: Annotated[list[UploadFile], File(description="Archivos .md, .txt o .pdf")]) -> dict:
    if not settings.google_configured:
        raise HTTPException(503, "GOOGLE_API_KEY no está configurada")
    if not files:
        raise HTTPException(400, "Selecciona al menos un documento")
    all_chunks = []
    try:
        for upload in files:
            data = await upload.read()
            source = upload.filename or "documento"
            if source.lower().endswith(".pdf"):
                from pypdf import PdfReader
                text = "\n".join(page.extract_text() or "" for page in PdfReader(io.BytesIO(data)).pages)
            else:
                text = data.decode("utf-8", errors="replace")
            if text.strip():
                all_chunks.extend(split_text(text, source))
        if not all_chunks:
            raise HTTPException(400, "Los documentos no contienen texto extraíble")
        embeddings = GoogleEmbedder(settings).embed_documents([chunk.text for chunk in all_chunks])
        indexed = store.add(all_chunks, embeddings)
        return {"documents": len(files), "chunks": indexed, "total_chunks": store.count()}
    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(502, f"No fue posible indexar los documentos: {error}") from error


@app.post("/query")
def query(request: QueryRequest) -> dict:
    if not request.question.strip():
        raise HTTPException(400, "La pregunta no puede estar vacía")
    if not settings.google_configured:
        raise HTTPException(503, "GOOGLE_API_KEY no está configurada")
    try:
        embedding = GoogleEmbedder(settings).embed_query(request.question)
        results = store.query(embedding, request.top_k)
        citations = [item for item in results if item["score"] >= settings.min_score]
        if not citations:
            return {"answer": ABSTENTION, "citations": [], "abstained": True}
        answer = GeminiGenerator(settings).generate(request.question, citations)
        return {"answer": answer, "citations": citations, "abstained": answer == ABSTENTION}
    except Exception as error:
        raise HTTPException(502, f"No fue posible consultar el sistema RAG: {error}") from error
