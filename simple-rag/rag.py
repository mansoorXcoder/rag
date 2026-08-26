import chromadb
from ollama import Client

from config import CHROMA_DB, EMBED_MODEL, LLM_MODEL, TOP_K


ollama = Client()
chroma = chromadb.PersistentClient(path=str(CHROMA_DB))
collection = chroma.get_collection("documents")


def ask(question: str):
    query_embedding = ollama.embed(
        model=EMBED_MODEL,
        input=question,
    )["embeddings"][0]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=TOP_K,
    )

    context = "\n\n".join(results["documents"][0])
    sources = results["metadatas"][0]

    prompt = f"""Answer using only the provided context.
If the answer is not in the context, say you don't know.

Context:
{context}

Question:
{question}
"""

    print("\nAnswer:\n")

    answer = ""

    for chunk in ollama.chat(
        model=LLM_MODEL,
        messages=[{"role": "user", "content": prompt}],
        stream=True,
    ):
        text = chunk["message"]["content"]
        print(text, end="", flush=True)
        answer += text

    print()

    return answer, sources


if __name__ == "__main__":
    while True:
        question = input("\nQuestion: ").strip()

        if question.lower() in {"exit", "quit"}:
            break

        _, sources = ask(question)

        print("\nSources:")
        for source in sources:
            print(f"- {source['source']} (chunk {source['chunk']})")