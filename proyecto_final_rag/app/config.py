from dataclasses import dataclass
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    google_api_key: str = os.getenv("GOOGLE_API_KEY", "")
    embedding_model: str = os.getenv("GOOGLE_EMBEDDING_MODEL", "gemini-embedding-001")
    generation_model: str = os.getenv("GOOGLE_GENERATION_MODEL", "gemini-3.5-flash-lite")
    chroma_path: Path = Path(os.getenv("CHROMA_PATH", "./chroma"))
    collection_name: str = os.getenv("CHROMA_COLLECTION", "curso-ia")
    min_score: float = float(os.getenv("MIN_SCORE", "0.35"))
    top_k: int = int(os.getenv("TOP_K", "3"))

    @property
    def google_configured(self) -> bool:
        return bool(self.google_api_key.strip())


settings = Settings()
