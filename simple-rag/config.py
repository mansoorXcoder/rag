from pathlib import Path

ROOT = Path(r"P:\Documents\Git\rag\simple-rag")

DOCUMENTS = ROOT / "documents"
CHROMA_DB = ROOT / "chroma_db"

LLM_MODEL = "llama3.1"
EMBED_MODEL = "nomic-embed-text"

CHUNK_SIZE = 800
CHUNK_OVERLAP = 120
TOP_K = 5