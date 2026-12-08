# Reporte técnico

## Dominio y corpus

El dominio es el funcionamiento de sistemas RAG para un curso de Inteligencia Artificial. El corpus contiene cinco documentos Markdown originales sobre RAG, embeddings, ChromaDB, FastAPI y Streamlit. Se cargan desde `data/` o mediante la UI. Cada documento se divide en fragmentos de 300 palabras con 60 palabras de solapamiento.

## Arquitectura

Streamlit es un cliente HTTP de FastAPI. FastAPI recibe archivos, extrae texto, crea chunks, solicita embeddings a Google AI y almacena explícitamente esos vectores en una colección ChromaDB persistente. Al consultar, solicita el embedding de la pregunta al mismo modelo, recupera top-k por distancia coseno y solo entonces llama a Gemini.

## Embeddings y generación

Los embeddings salen de Google AI con `gemini-embedding-001`; la generación sale de Gemini con `gemini-3.5-flash-lite`. Son responsabilidades distintas: el embedding permite recuperar y Gemini redacta. El prompt enumera la evidencia como `[1]`, `[2]` y obliga al modelo a responder en español, citar y no usar conocimiento externo.

## Abstención

La API convierte la distancia coseno de ChromaDB en `score = 1 - distance`. Solo pasa a Gemini resultados con `score >= MIN_SCORE`, cuyo valor predeterminado es `0.35`. Si ningún chunk pasa el umbral, devuelve `abstained: true` y “No tengo evidencia suficiente...”. La demostración debe incluir una pregunta sobre el dominio y otra, como una receta de cocina, que no esté en el corpus.

## Persistencia y límites

ChromaDB usa `PersistentClient` en `chroma/`, por lo que reiniciar FastAPI conserva el índice. La carpeta está excluida de git. Los PDF con texto se soportan con `pypdf`; los PDF escaneados requieren OCR. La aplicación depende de la clave, cuota y conectividad de Google AI, y la evaluación formal debe añadir un conjunto anotado de preguntas y fragmentos relevantes.
