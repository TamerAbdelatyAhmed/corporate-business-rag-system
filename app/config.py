import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv() # reads the .env file and loads the environment variables

def _required(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise ValueError(f"Environment variable '{name}' is required")
    return value

@dataclass
class Settings:
    groq_api_key: str = _required("GROQ_API_KEY")
    groq_model: str = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
    qdrant_url: str = _required("QDRANT_URL")
    qdrant_api_key: str = _required("QDRANT_API_KEY")
    collection_name: str = os.getenv("QDRANT_COLLECTION", "rag_course")
    gemini_api_key: str = _required("GEMINI_API_KEY")
    embedding_model: str = os.getenv("EMBEDDING_MODEL", "gemini-embedding-001")
    embedding_dimension: int = int(os.getenv("EMBEDDING_DIMENSION", "768"))

settings = Settings()
