from __future__ import annotations

import os

import requests
import streamlit as st
from dotenv import load_dotenv


load_dotenv()
API_URL = os.getenv("API_URL", "http://localhost:8000")
st.set_page_config(page_title="Asistente RAG", page_icon="📚")
st.title("📚 Asistente RAG del curso de IA")
st.caption("Streamlit → FastAPI → Google AI + ChromaDB")

with st.sidebar:
    st.header("Índice")
    try:
        health = requests.get(f"{API_URL}/health", timeout=5).json()
        st.success(f"API activa · {health['chunks']} chunks")
        if not health.get("google_configured"):
            st.warning("La API no tiene GOOGLE_API_KEY configurada.")
    except requests.RequestException:
        st.error(f"No se puede conectar con {API_URL}")
    uploads = st.file_uploader("Documentos (.md, .txt, .pdf)", type=["md", "txt", "pdf"], accept_multiple_files=True)
    if st.button("Indexar documentos", disabled=not uploads):
        try:
            payload = [("files", (file.name, file.getvalue(), file.type)) for file in uploads]
            response = requests.post(f"{API_URL}/ingest", files=payload, timeout=180)
            if response.ok:
                st.success(response.json())
            else:
                st.error(response.text)
        except requests.RequestException as error:
            st.error(f"Error de API: {error}")

question = st.text_area("Pregunta", placeholder="¿Qué explica el corpus sobre embeddings?")
top_k = st.slider("Chunks a recuperar", 1, 5, 3)
if st.button("Preguntar", type="primary"):
    if not question.strip():
        st.warning("Escribe una pregunta.")
    else:
        try:
            response = requests.post(f"{API_URL}/query", json={"question": question, "top_k": top_k}, timeout=120)
            if response.ok:
                result = response.json()
                if result["abstained"]:
                    st.warning(result["answer"])
                else:
                    st.markdown(result["answer"])
                st.subheader("Evidencia recuperada")
                for index, citation in enumerate(result["citations"], 1):
                    with st.expander(f"[{index}] {citation['source']} · score {citation['score']:.3f}"):
                        st.write(citation["text"])
            else:
                st.error(response.text)
        except requests.RequestException as error:
            st.error(f"Error de API: {error}")
