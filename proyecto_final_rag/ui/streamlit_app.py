from __future__ import annotations

import html
import os

import requests
import streamlit as st
from dotenv import load_dotenv


load_dotenv()
API_URL = os.getenv("API_URL", "http://localhost:8000")

PRESET_QUESTIONS = [
    ("Portal 2", "¿Quién desarrolló Portal 2 y en qué consiste su jugabilidad?"),
    ("Zelda: BotW", "¿Cómo reinventa Breath of the Wild el diseño de mundo abierto?"),
]


def _svg_wrapper(pixels: str, size: int = 48, viewbox: str = "0 0 16 16") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="{viewbox}" shape-rendering="crispEdges" '
        f'style="image-rendering:pixelated;display:block;flex-shrink:0;">{pixels}</svg>'
    )


def pixel_icon_computer(size: int = 56) -> str:
    """16x16 retro CRT computer mascot sprite."""
    pixels = """
    <rect x="3" y="1" width="10" height="1" fill="#e8e2cc"/>
    <rect x="2" y="2" width="11" height="8" fill="#e8e2cc"/>
    <rect x="13" y="2" width="1" height="8" fill="#a89f88"/>
    <rect x="2" y="10" width="12" height="1" fill="#a89f88"/>
    <rect x="4" y="3" width="8" height="6" fill="#0e1424"/>
    <rect x="4" y="3" width="8" height="1" fill="#18223d"/>
    <rect x="5" y="5" width="1" height="2" fill="#4cc9f0"/>
    <rect x="10" y="5" width="1" height="2" fill="#4cc9f0"/>
    <rect x="7" y="7" width="2" height="1" fill="#06d6a0"/>
    <rect x="11" y="10" width="1" height="1" fill="#06d6a0"/>
    <rect x="6" y="11" width="4" height="1" fill="#6f6a7d"/>
    <rect x="2" y="12" width="12" height="2" fill="#cbc3ad"/>
    <rect x="2" y="14" width="12" height="1" fill="#8b8370"/>
    <rect x="4" y="13" width="2" height="1" fill="#ffd166"/>
    <rect x="7" y="13" width="4" height="1" fill="#4a4757"/>
    """
    return _svg_wrapper(pixels, size=size)


def pixel_icon_floppy(size: int = 28) -> str:
    """16x16 retro 3.5-inch floppy disk sprite."""
    pixels = """
    <rect x="2" y="1" width="11" height="1" fill="#4cc9f0"/>
    <rect x="2" y="2" width="12" height="12" fill="#3a86ff"/>
    <rect x="13" y="2" width="1" height="12" fill="#2357ad"/>
    <rect x="2" y="14" width="12" height="1" fill="#2357ad"/>
    <rect x="4" y="1" width="7" height="5" fill="#e2e8f0"/>
    <rect x="8" y="2" width="2" height="3" fill="#2357ad"/>
    <rect x="4" y="8" width="8" height="6" fill="#f4f1de"/>
    <rect x="4" y="8" width="8" height="2" fill="#ffd166"/>
    <rect x="5" y="11" width="6" height="1" fill="#8d99ae"/>
    <rect x="5" y="13" width="4" height="1" fill="#8d99ae"/>
    """
    return _svg_wrapper(pixels, size=size)


def pixel_icon_scroll(size: int = 24) -> str:
    """16x16 retro parchment scroll / tome sprite."""
    pixels = """
    <rect x="3" y="2" width="10" height="2" fill="#ffd166"/>
    <rect x="2" y="3" width="1" height="2" fill="#c98a00"/>
    <rect x="13" y="3" width="1" height="2" fill="#c98a00"/>
    <rect x="4" y="4" width="8" height="8" fill="#f4f1de"/>
    <rect x="11" y="4" width="1" height="8" fill="#d6cfb8"/>
    <rect x="5" y="6" width="5" height="1" fill="#4a4e69"/>
    <rect x="5" y="8" width="6" height="1" fill="#4a4e69"/>
    <rect x="5" y="10" width="4" height="1" fill="#4cc9f0"/>
    <rect x="3" y="12" width="10" height="2" fill="#ffd166"/>
    <rect x="2" y="12" width="1" height="2" fill="#c98a00"/>
    <rect x="13" y="12" width="1" height="2" fill="#c98a00"/>
    """
    return _svg_wrapper(pixels, size=size)


def inject_pixel_theme() -> None:
    """Apply retro 8-bit/16-bit Pixel Art CSS styling across Streamlit components."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Pixelify+Sans:wght@400;500;600;700&family=Press+Start+2P&family=VT323&display=swap');

        :root {
            --px-bg: #141422;
            --px-bg-grid: #19192b;
            --px-panel: #1e1e36;
            --px-panel-dark: #10101d;
            --px-border: #f4f1de;
            --px-border-dim: #464672;
            --px-shadow: #07070e;
            --px-gold: #ffd166;
            --px-gold-dark: #b88414;
            --px-cyan: #4cc9f0;
            --px-mint: #06d6a0;
            --px-coral: #ef476f;
            --px-text: #f4f1de;
            --px-muted: #a9acc9;
        }

        /* Global Pixel Canvas */
        .stApp {
            background-color: var(--px-bg);
            background-image:
                linear-gradient(90deg, rgba(255,255,255,0.025) 1px, transparent 1px),
                linear-gradient(180deg, rgba(255,255,255,0.025) 1px, transparent 1px);
            background-size: 16px 16px;
            color: var(--px-text);
            font-family: 'Pixelify Sans', 'VT323', monospace;
        }

        /* Keep top toolbar minimal but preserve sidebar toggle */
        header[data-testid="stHeader"] {
            background: rgba(20, 20, 34, 0.85) !important;
            border-bottom: 2px solid var(--px-border-dim);
        }

        .main .block-container {
            max-width: 960px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }

        /* Typography */
        h1, h2, h3, .px-arcade-font {
            font-family: 'Press Start 2P', 'Pixelify Sans', monospace !important;
            letter-spacing: 0.03em;
        }

        p, li, label, span, div {
            font-family: 'Pixelify Sans', monospace;
        }

        /* Force zero radius everywhere for authentic pixel edges */
        .stApp *, .stApp *::before, .stApp *::after {
            border-radius: 0px !important;
        }

        /* Sidebar Cartridge Panel */
        section[data-testid="stSidebar"] {
            background-color: #111120 !important;
            border-right: 4px solid var(--px-border-dim) !important;
            box-shadow: 4px 0 0 var(--px-shadow);
        }

        section[data-testid="stSidebar"] .block-container {
            padding-top: 1.4rem;
        }

        /* Pixel Hero Banner */
        .px-hero {
            background: linear-gradient(180deg, #21213d 0%, #18182e 100%);
            border: 3px solid var(--px-border);
            box-shadow: 6px 6px 0 var(--px-shadow);
            padding: 1.25rem 1.4rem;
            margin-bottom: 1.25rem;
            position: relative;
            overflow: hidden;
        }

        .px-hero::after {
            content: "";
            position: absolute;
            inset: 0;
            background: repeating-linear-gradient(
                0deg,
                rgba(0, 0, 0, 0.14) 0px,
                rgba(0, 0, 0, 0.14) 2px,
                transparent 2px,
                transparent 4px
            );
            pointer-events: none;
        }

        .px-hero-inner {
            display: flex;
            align-items: center;
            gap: 1.15rem;
            position: relative;
            z-index: 1;
        }

        .px-sprite-frame {
            background: #10101d;
            border: 3px solid var(--px-cyan);
            box-shadow: 4px 4px 0 var(--px-shadow);
            padding: 8px;
        }

        .px-badge {
            display: inline-block;
            background: var(--px-gold);
            color: #12121f;
            font-family: 'Press Start 2P', monospace;
            font-size: 0.58rem;
            padding: 4px 8px;
            border: 2px solid #fff3c4;
            box-shadow: 2px 2px 0 var(--px-shadow);
            margin-bottom: 0.55rem;
        }

        .px-hero-title {
            font-family: 'Press Start 2P', monospace;
            font-size: 1.18rem;
            line-height: 1.5;
            color: var(--px-text);
            text-shadow: 3px 3px 0 var(--px-shadow);
            margin: 0 0 0.45rem 0;
        }

        .px-pipeline {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.4rem;
            font-size: 0.9rem;
            color: var(--px-muted);
        }

        .px-chip {
            background: #10101d;
            border: 2px solid var(--px-border-dim);
            padding: 2px 8px;
            color: var(--px-cyan);
            font-size: 0.85rem;
            font-weight: 600;
        }

        /* Sidebar Cards */
        .px-side-title {
            display: flex;
            align-items: center;
            gap: 0.65rem;
            background: #1a1a30;
            border: 3px solid var(--px-cyan);
            box-shadow: 4px 4px 0 var(--px-shadow);
            padding: 0.65rem 0.75rem;
            margin-bottom: 1rem;
        }

        .px-side-title span {
            font-family: 'Press Start 2P', monospace;
            font-size: 0.72rem;
            color: var(--px-text);
            line-height: 1.4;
        }

        .px-hud-box {
            background: #0d0d18;
            border: 3px solid var(--px-border-dim);
            box-shadow: 4px 4px 0 var(--px-shadow);
            padding: 0.8rem 0.9rem;
            margin-bottom: 1rem;
        }

        .px-hud-row {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 0.25rem 0;
            font-size: 0.95rem;
            border-bottom: 2px dashed #242442;
        }

        .px-hud-row:last-child {
            border-bottom: none;
        }

        .px-hud-label {
            color: var(--px-muted);
            font-size: 0.88rem;
        }

        .px-status-ok {
            color: var(--px-mint);
            font-family: 'Press Start 2P', monospace;
            font-size: 0.62rem;
        }

        .px-status-err {
            color: var(--px-coral);
            font-family: 'Press Start 2P', monospace;
            font-size: 0.62rem;
        }

        .px-status-warn {
            color: var(--px-gold);
            font-family: 'Press Start 2P', monospace;
            font-size: 0.62rem;
        }

        .px-counter {
            font-family: 'Press Start 2P', monospace;
            font-size: 0.78rem;
            color: var(--px-gold);
            background: #1a1a30;
            border: 2px solid var(--px-gold-dark);
            padding: 3px 7px;
        }

        /* Section Subheaders */
        .px-section-label {
            display: flex;
            align-items: center;
            gap: 0.55rem;
            font-family: 'Press Start 2P', monospace;
            font-size: 0.72rem;
            color: var(--px-gold);
            margin: 0.75rem 0 0.55rem 0;
            text-shadow: 2px 2px 0 var(--px-shadow);
        }

        /* Buttons: tactile 8-bit click */
        .stButton > button {
            font-family: 'Press Start 2P', 'Pixelify Sans', monospace !important;
            font-size: 0.68rem !important;
            line-height: 1.4 !important;
            border: 3px solid var(--px-border) !important;
            background-color: #262645 !important;
            color: var(--px-text) !important;
            box-shadow: 4px 4px 0 var(--px-shadow) !important;
            padding: 0.65rem 0.95rem !important;
            transition: transform 0.05s steps(2), box-shadow 0.05s steps(2), background-color 0.1s steps(2) !important;
        }

        .stButton > button:hover:not(:disabled) {
            background-color: #32325c !important;
            border-color: var(--px-cyan) !important;
            color: var(--px-cyan) !important;
            transform: translate(-1px, -1px);
            box-shadow: 5px 5px 0 var(--px-shadow) !important;
        }

        .stButton > button:active:not(:disabled) {
            transform: translate(3px, 3px) !important;
            box-shadow: 1px 1px 0 var(--px-shadow) !important;
        }

        .stButton > button:disabled {
            opacity: 0.45 !important;
            border-color: var(--px-border-dim) !important;
        }

        .stButton > button[kind="primary"] {
            background-color: var(--px-gold) !important;
            color: #141422 !important;
            border-color: #fff3c4 !important;
            box-shadow: 4px 4px 0 var(--px-gold-dark), 6px 6px 0 var(--px-shadow) !important;
        }

        .stButton > button[kind="primary"]:hover:not(:disabled) {
            background-color: #ffe08a !important;
            color: #141422 !important;
            border-color: #ffffff !important;
        }

        .stButton > button[kind="primary"]:active:not(:disabled) {
            box-shadow: 1px 1px 0 var(--px-gold-dark) !important;
        }

        /* Text Area */
        div[data-testid="stTextArea"] label p {
            font-family: 'Press Start 2P', monospace !important;
            font-size: 0.7rem !important;
            color: var(--px-cyan) !important;
            margin-bottom: 0.35rem;
        }

        div[data-testid="stTextArea"] textarea {
            background-color: var(--px-panel-dark) !important;
            color: var(--px-text) !important;
            border: 3px solid var(--px-cyan) !important;
            box-shadow: 4px 4px 0 var(--px-shadow) !important;
            font-family: 'Pixelify Sans', monospace !important;
            font-size: 1.08rem !important;
            padding: 0.75rem !important;
        }

        div[data-testid="stTextArea"] textarea:focus {
            border-color: var(--px-gold) !important;
            outline: none !important;
        }

        /* Slider */
        div[data-testid="stSlider"] label p {
            font-family: 'Press Start 2P', monospace !important;
            font-size: 0.65rem !important;
            color: var(--px-muted) !important;
        }

        /* File Uploader */
        div[data-testid="stFileUploader"] label p {
            font-family: 'Press Start 2P', monospace !important;
            font-size: 0.62rem !important;
            color: var(--px-cyan) !important;
        }

        section[data-testid="stFileUploaderDropzone"] {
            background-color: #151528 !important;
            border: 3px dashed var(--px-cyan) !important;
            box-shadow: 4px 4px 0 var(--px-shadow);
            padding: 0.85rem !important;
        }

        section[data-testid="stFileUploaderDropzone"] button {
            border: 2px solid var(--px-border) !important;
            background: #242444 !important;
            color: var(--px-text) !important;
            box-shadow: 2px 2px 0 var(--px-shadow) !important;
        }

        /* RPG Dialogue Container via :has() marker */
        div[data-testid="stVerticalBlockBorderWrapper"]:has(.px-rpg-anchor) {
            background-color: #181830 !important;
            border: 4px solid var(--px-border) !important;
            box-shadow: 0 0 0 3px #10101d, 7px 7px 0 var(--px-shadow) !important;
            padding: 0.5rem 0.75rem !important;
            margin-top: 0.75rem;
            margin-bottom: 1.15rem;
        }

        div[data-testid="stVerticalBlockBorderWrapper"]:has(.px-rpg-abstain) {
            background-color: #251724 !important;
            border: 4px solid var(--px-coral) !important;
            box-shadow: 0 0 0 3px #10101d, 7px 7px 0 var(--px-shadow) !important;
        }

        .px-rpg-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 3px solid var(--px-border-dim);
            padding-bottom: 0.5rem;
            margin-bottom: 0.65rem;
        }

        .px-rpg-speaker {
            font-family: 'Press Start 2P', monospace;
            font-size: 0.68rem;
            color: var(--px-mint);
        }

        .px-rpg-abstain .px-rpg-speaker,
        .px-rpg-speaker-warn {
            font-family: 'Press Start 2P', monospace;
            font-size: 0.68rem;
            color: var(--px-coral);
        }

        @keyframes px-blink {
            0%, 49% { opacity: 1; }
            50%, 100% { opacity: 0; }
        }

        .px-cursor {
            font-family: 'Press Start 2P', monospace;
            font-size: 0.75rem;
            color: var(--px-gold);
            animation: px-blink 1s infinite;
        }

        /* Expanders (Retrieved Citations) */
        div[data-testid="stExpander"] {
            background-color: var(--px-panel) !important;
            border: 3px solid var(--px-border-dim) !important;
            box-shadow: 4px 4px 0 var(--px-shadow) !important;
            margin-bottom: 0.65rem;
        }

        div[data-testid="stExpander"] summary {
            background-color: #21213d !important;
            padding: 0.65rem 0.85rem !important;
        }

        div[data-testid="stExpander"] summary:hover {
            background-color: #29294b !important;
        }

        div[data-testid="stExpander"] summary p {
            font-family: 'Pixelify Sans', monospace !important;
            font-size: 1rem !important;
            font-weight: 600 !important;
            color: var(--px-gold) !important;
        }

        /* Alerts */
        div[data-testid="stAlert"] {
            border: 3px solid var(--px-border-dim) !important;
            box-shadow: 4px 4px 0 var(--px-shadow) !important;
            background-color: #1b1b32 !important;
        }

        /* Segmented 8-bit Score Bar */
        .px-score-row {
            display: flex;
            align-items: center;
            justify-content: space-between;
            flex-wrap: wrap;
            gap: 0.5rem;
            background: #10101d;
            border: 2px solid var(--px-border-dim);
            padding: 0.45rem 0.65rem;
            margin-bottom: 0.65rem;
        }

        .px-score-blocks {
            display: flex;
            gap: 3px;
            align-items: center;
        }

        .px-block-on {
            width: 12px;
            height: 12px;
            background: var(--px-mint);
            border: 1px solid #048a66;
        }

        .px-block-mid {
            width: 12px;
            height: 12px;
            background: var(--px-gold);
            border: 1px solid #b88414;
        }

        .px-block-off {
            width: 12px;
            height: 12px;
            background: #23233d;
            border: 1px solid #353559;
        }

        .px-chunk-text {
            background: #10101d;
            border-left: 4px solid var(--px-cyan);
            padding: 0.7rem 0.85rem;
            font-size: 0.98rem;
            line-height: 1.55;
            color: var(--px-text);
            white-space: pre-wrap;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_hero() -> None:
    st.markdown(
        f"""
        <div class="px-hero">
            <div class="px-hero-inner">
                <div class="px-sprite-frame">{pixel_icon_computer(56)}</div>
                <div>
                    <div class="px-badge">8-BIT RAG SYSTEM · READY</div>
                    <h1 class="px-hero-title">ASISTENTE RAG DEL CURSO DE IA</h1>
                    <div class="px-pipeline">
                        <span class="px-chip">STREAMLIT</span>
                        <span>►</span>
                        <span class="px-chip">FASTAPI</span>
                        <span>►</span>
                        <span class="px-chip">GOOGLE AI + CHROMADB</span>
                    </div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_score_bar(source: str, score: float) -> str:
    clamped = max(0.0, min(1.0, float(score)))
    filled = round(clamped * 10)
    block_class = "px-block-on" if clamped >= 0.6 else "px-block-mid"
    blocks = "".join(
        f'<span class="{block_class if i < filled else "px-block-off"}"></span>'
        for i in range(10)
    )
    safe_source = html.escape(source)
    return (
        f'<div class="px-score-row">'
        f'<span><strong style="color:#4cc9f0;">SRC:</strong> {safe_source}</span>'
        f'<div style="display:flex;align-items:center;gap:0.6rem;">'
        f'<div class="px-score-blocks" title="Similitud {score:.3f}">{blocks}</div>'
        f'<span class="px-counter">{score:.3f}</span>'
        f'</div>'
        f'</div>'
    )


def render_sidebar() -> None:
    with st.sidebar:
        st.markdown(
            f'<div class="px-side-title">{pixel_icon_floppy(28)}<span>ÍNDICE DE MEMORIA</span></div>',
            unsafe_allow_html=True,
        )

        try:
            health = requests.get(f"{API_URL}/health", timeout=5).json()
            chunks = int(health.get("chunks", 0))
            google_ok = bool(health.get("google_configured"))
            key_html = (
                '<span class="px-status-ok">READY</span>'
                if google_ok
                else '<span class="px-status-warn">MISSING</span>'
            )
            st.markdown(
                f"""
                <div class="px-hud-box">
                    <div class="px-hud-row">
                        <span class="px-hud-label">API STATUS</span>
                        <span class="px-status-ok">● ONLINE</span>
                    </div>
                    <div class="px-hud-row">
                        <span class="px-hud-label">CHUNKS</span>
                        <span class="px-counter">{chunks:04d}</span>
                    </div>
                    <div class="px-hud-row">
                        <span class="px-hud-label">GOOGLE KEY</span>
                        {key_html}
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if not google_ok:
                st.warning("La API no tiene GOOGLE_API_KEY configurada.")
        except requests.RequestException:
            st.markdown(
                """
                <div class="px-hud-box">
                    <div class="px-hud-row">
                        <span class="px-hud-label">API STATUS</span>
                        <span class="px-status-err">▲ OFFLINE</span>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.error(f"No se puede conectar con {API_URL}")

        uploads = st.file_uploader(
            "DOCUMENTOS (.MD, .TXT, .PDF)",
            type=["md", "txt", "pdf"],
            accept_multiple_files=True,
        )
        if st.button("▶ INDEXAR DOCUMENTOS", disabled=not uploads, use_container_width=True):
            try:
                payload = [("files", (file.name, file.getvalue(), file.type)) for file in uploads]
                with st.spinner("Cargando cartuchos..."):
                    response = requests.post(f"{API_URL}/ingest", files=payload, timeout=180)
                if response.ok:
                    data = response.json()
                    st.success(
                        f"Indexados {data.get('documents', 0)} doc(s) · "
                        f"+{data.get('chunks', 0)} chunks (Total: {data.get('total_chunks', 0)})"
                    )
                    st.rerun()
                else:
                    st.error(response.text)
            except requests.RequestException as error:
                st.error(f"Error de API: {error}")


def render_answer_and_citations(result: dict) -> None:
    abstained = bool(result.get("abstained"))
    anchor_class = "px-rpg-anchor px-rpg-abstain" if abstained else "px-rpg-anchor"
    speaker_class = "px-rpg-speaker-warn" if abstained else "px-rpg-speaker"
    speaker_text = (
        "[!] ABSTENCIÓN · SIN EVIDENCIA SUFICIENTE"
        if abstained
        else "► RESPUESTA DEL ORÁCULO"
    )

    with st.container(border=True):
        st.markdown(
            f"""
            <div class="{anchor_class}"></div>
            <div class="px-rpg-header">
                <span class="{speaker_class}">{speaker_text}</span>
                <span class="px-cursor">▼</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if abstained:
            st.warning(result["answer"])
        else:
            st.markdown(result["answer"])

    citations = result.get("citations") or []
    st.markdown(
        f'<div class="px-section-label">{pixel_icon_scroll(20)}'
        f'<span>EVIDENCIA RECUPERADA ({len(citations)})</span></div>',
        unsafe_allow_html=True,
    )
    if not citations:
        st.info("Ningún fragmento superó el umbral mínimo de similitud.")
        return

    for index, citation in enumerate(citations, 1):
        title = f"[{index}] {citation['source']} · score {citation['score']:.3f}"
        with st.expander(title):
            st.markdown(render_score_bar(citation["source"], citation["score"]), unsafe_allow_html=True)
            safe_text = html.escape(citation["text"])
            st.markdown(f'<div class="px-chunk-text">{safe_text}</div>', unsafe_allow_html=True)


def main() -> None:
    st.set_page_config(page_title="Asistente RAG · Pixel Edition", page_icon="👾", layout="wide")
    inject_pixel_theme()
    render_hero()
    render_sidebar()

    if "question_input" not in st.session_state:
        st.session_state["question_input"] = ""

    st.markdown('<div class="px-section-label"><span>► PRUEBAS RÁPIDAS</span></div>', unsafe_allow_html=True)
    preset_cols = st.columns(len(PRESET_QUESTIONS))
    for col, (label, prompt_text) in zip(preset_cols, PRESET_QUESTIONS):
        if col.button(f"⚡ {label}", key=f"preset_{label}", use_container_width=True):
            st.session_state["question_input"] = prompt_text
            st.rerun()

    question = st.text_area(
        "PREGUNTA AL CORPUS",
        key="question_input",
        placeholder="Ej. ¿Quién creó Tetris o qué mecánicas innovó Super Mario 64?",
        height=110,
    )

    ctrl_col, btn_col = st.columns([3, 1], vertical_alignment="bottom")
    with ctrl_col:
        top_k = st.slider("CHUNKS A RECUPERAR (TOP-K)", 1, 5, 3)
    with btn_col:
        ask_clicked = st.button("★ PREGUNTAR", type="primary", use_container_width=True)

    if ask_clicked:
        if not question.strip():
            st.warning("Escribe una pregunta.")
        else:
            try:
                with st.spinner("Consultando el grimorio vectorial..."):
                    response = requests.post(
                        f"{API_URL}/query",
                        json={"question": question, "top_k": top_k},
                        timeout=120,
                    )
                if response.ok:
                    st.session_state["last_result"] = response.json()
                else:
                    st.error(response.text)
            except requests.RequestException as error:
                st.error(f"Error de API: {error}")

    if "last_result" in st.session_state:
        render_answer_and_citations(st.session_state["last_result"])


if __name__ == "__main__":
    main()
