from __future__ import annotations

from google import genai

from .config import Settings


ABSTENTION = "No tengo evidencia suficiente en el corpus para responder esa pregunta."


class GeminiGenerator:
    def __init__(self, settings: Settings):
        if not settings.google_configured:
            raise RuntimeError("GOOGLE_API_KEY no está configurada")
        self.settings = settings
        self.client = genai.Client(api_key=settings.google_api_key)

    def generate(self, question: str, citations: list[dict]) -> str:
        evidence = "\n\n".join(f"[{i}] {item['text']}" for i, item in enumerate(citations, 1))
        prompt = f"""Eres un asistente académico. Responde en español.
Usa únicamente la evidencia entre <evidencia> y </evidencia>.
Cada afirmación debe incluir la cita [n] del fragmento que la respalda.
Si la evidencia no responde la pregunta, responde exactamente:
{ABSTENTION}
No uses conocimiento externo ni inventes fuentes.

Pregunta: {question}
<evidencia>
{evidence}
</evidencia>"""
        response = self.client.models.generate_content(model=self.settings.generation_model, contents=prompt)
        return (response.text or ABSTENTION).strip()
