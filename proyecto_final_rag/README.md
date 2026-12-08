# Proyecto final — Sistema RAG

Sistema RAG con Streamlit, FastAPI, ChromaDB y Google AI. La interfaz nunca accede directamente a ChromaDB ni a Google AI: todo pasa por FastAPI.

## Presentación

- [Video de presentación](https://drive.google.com/file/d/1e8sjEnIjOi75BDqMAloMxL0ykC4kl1MA/view?usp=sharing) (también disponible en [video.md](video.md))

## Arquitectura

```text
Streamlit :8501 → HTTP JSON → FastAPI :8000 → Google AI + ChromaDB
```

- Google AI genera embeddings para documentos y preguntas con el mismo modelo.
- ChromaDB persiste los chunks y ejecuta la recuperación top-k.
- Gemini genera en español usando únicamente los chunks recuperados.
- Si ningún resultado supera `MIN_SCORE`, la API se abstiene.

## Instalación

```bash
cd proyecto_final_rag
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Obtén la clave en [Google AI Studio](https://aistudio.google.com/apikey) y coloca `GOOGLE_API_KEY=...` en `.env`. No subas `.env`. El modelo de generación predeterminado es `gemini-3.5-flash-lite`, una opción económica para este prototipo.

## Ejecución

```bash
uvicorn app.main:app --reload --port 8000
```

En otra terminal:

```bash
streamlit run ui/streamlit_app.py
```

Abre `http://localhost:8501`. La documentación de la API está en `http://localhost:8000/docs`.

El corpus incluye cinco documentos Markdown en `data/`. También puedes probar la API:

```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/ingest -F 'files=@data/01_rag.md'
curl -X POST http://localhost:8000/query -H 'Content-Type: application/json' -d '{"question":"¿Qué hace ChromaDB?","top_k":3}'
```

## Abstención y citas

La API convierte la distancia coseno de ChromaDB en `score = 1 - distance`. Solo envía a Gemini los chunks con `score >= MIN_SCORE` (por defecto `0.35`). Si ninguno alcanza el umbral, devuelve `abstained: true`. Gemini recibe los chunks numerados y debe citar `[n]`; la UI muestra el mismo texto, origen y score.

## Corpus y limitaciones

El corpus es un conjunto original de cinco documentos sobre RAG, embeddings, ChromaDB, FastAPI y Streamlit. Cada documento se divide en chunks de 300 palabras con 60 palabras de solapamiento. Los PDF con texto se aceptan mediante `pypdf`; los PDF escaneados requieren OCR y no forman parte del alcance.

La clave de Google y la generación dependen de cuota y conectividad. Chroma es persistente en `chroma/`, por lo que reiniciar FastAPI no elimina el índice.

## Verificación manual

Prueba tres preguntas del dominio, por ejemplo “¿Qué es un embedding?”, y una fuera del dominio, como “¿Cuál es la receta de una paella?”. La primera debe devolver citas; la segunda debe abstenerse.
