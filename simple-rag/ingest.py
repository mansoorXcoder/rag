import hashlib
from pathlib import Path

import chromadb
from ollama import Client
from pypdf import PdfReader

from config import (
    CHROMA_DB,
    CHUNK_OVERLAP,
    CHUNK_SIZE,
    DOCUMENTS,
    EMBED_MODEL,
)

SUPPORTED = {".txt", ".md", ".pdf"}
BATCH_SIZE = 16

ollama = Client()
chroma = chromadb.PersistentClient(path=str(CHROMA_DB))
collection = chroma.get_or_create_collection("documents")


def load_file(path: Path) -> str:
    if path.suffix.lower() in {".txt", ".md"}:
        return path.read_text(encoding="utf-8")

    return "\n".join(
        page.extract_text() or ""
        for page in PdfReader(path).pages
    )


def chunk_text(text: str) -> list[str]:
    text = " ".join(text.split())

    chunks = []
    start = 0
    step = CHUNK_SIZE - CHUNK_OVERLAP

    while start < len(text):
        chunk = text[start:start + CHUNK_SIZE].strip()

        if chunk:
            chunks.append(chunk)

        start += step

    return chunks


def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def embed_batch(texts: list[str]) -> list[list[float]]:
    return ollama.embed(
        model=EMBED_MODEL,
        input=texts,
    )["embeddings"]


def ingest():
    files = {
        str(path.relative_to(DOCUMENTS)): path
        for path in DOCUMENTS.rglob("*")
        if path.is_file() and path.suffix.lower() in SUPPORTED
    }

    existing = collection.get(include=["metadatas"])
    existing_files = {
        m["source"]: m["file_hash"]
        for m in existing["metadatas"]
        if m and "file_hash" in m
    }

    pending = []

    for source, path in files.items():
        digest = file_hash(path)

        if existing_files.get(source) == digest:
            continue

        chunks = chunk_text(load_file(path))

        for i, chunk in enumerate(chunks):
            pending.append({
                "id": f"{source}:{i}",
                "text": chunk,
                "metadata": {
                    "source": source,
                    "chunk": i,
                    "file_hash": digest,
                },
            })

        if source in existing_files:
            collection.delete(
                where={"source": source}
            )

    for i in range(0, len(pending), BATCH_SIZE):
        batch = pending[i:i + BATCH_SIZE]
        texts = [item["text"] for item in batch]

        embeddings = embed_batch(texts)

        collection.upsert(
            ids=[item["id"] for item in batch],
            documents=texts,
            metadatas=[item["metadata"] for item in batch],
            embeddings=embeddings,
        )

        print(f"Indexed {min(i + BATCH_SIZE, len(pending))}/{len(pending)} chunks")

    current_sources = set(files)

    for source in existing_files:
        if source not in current_sources:
            collection.delete(where={"source": source})

    if not pending:
        print("Nothing new to index.")
    else:
        print(f"Indexed: {len(pending)} chunks")


if __name__ == "__main__":
    ingest()