# Proyecto final — Sistema RAG (Streamlit + FastAPI + ChromaDB + Google AI)

Este archivo conserva la especificación de entrega utilizada para implementar el proyecto. El código correspondiente está en `app/` y `ui/`.

## Objetivo

Desarrollar un sistema RAG completo donde Streamlit sea la única UI, FastAPI la única API, ChromaDB el índice vectorial persistente y Google AI la fuente de embeddings y generación con Gemini.

## Flujo obligatorio

```text
Usuario → Streamlit :8501 → HTTP JSON → FastAPI :8000
                                      ├── Google AI: embeddings
                                      ├── ChromaDB: persistencia y top-k
                                      └── Google AI: Gemini con evidencia
```

La API implementa `GET /health`, `POST /ingest` y `POST /query`. La respuesta de consulta incluye `answer`, `citations` y `abstained`. La UI permite cargar documentos, indexarlos, hacer preguntas y visualizar texto, origen y score de cada chunk.

## Requisitos cubiertos

- Google AI usa el mismo modelo de embeddings para documentos y preguntas.
- ChromaDB usa una colección persistente en `chroma/` y recibe embeddings calculados explícitamente por Google AI.
- Gemini recibe chunks numerados `[1]`, `[2]` y debe responder en español con citas.
- El backend se abstiene cuando ningún resultado supera `MIN_SCORE`.
- El corpus trae cinco documentos Markdown originales.
- `.env.example` documenta `GOOGLE_API_KEY`; `.env` y `chroma/` están ignorados por git.
- FastAPI publica OpenAPI en `/docs`.
- Streamlit solo consume FastAPI mediante HTTP.

## Entrega y demostración

Crear el entorno con `python3 -m venv .venv`, instalar `requirements.txt`, copiar `.env.example` a `.env`, configurar la clave de [Google AI Studio](https://aistudio.google.com/apikey), iniciar Uvicorn y luego Streamlit. Demostrar una respuesta con citas, la misma consulta en `/docs` y una pregunta fuera del corpus que produzca abstención.

El reporte técnico se encuentra en `REPORTE.md`.
