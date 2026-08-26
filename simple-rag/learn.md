# Learn — Simple RAG

This file contains the important concepts, technologies, packages, and lessons learned while building this RAG system.

---

## 1. RAG

**RAG = Retrieval-Augmented Generation.**

Instead of asking an LLM to answer only from its training knowledge:

```text
Question
   ↓
Retrieve relevant information
   ↓
Give information to LLM
   ↓
Generate answer
```

RAG helps an LLM answer questions using our own documents.

---

## 2. Ollama

Ollama runs LLMs and embedding models locally.

We currently use:

```text
llama3.1
nomic-embed-text
```

`llama3.1` generates answers.

`nomic-embed-text` converts text into vectors for semantic search.

---

## 3. Llama 3.1

Our local generation model.

It receives:

```text
Question + Retrieved Context
```

and generates the final answer.

---

## 4. Embeddings

An embedding converts text into a numerical vector.

Example:

```text
"What is blockchain?"
        ↓
[0.12, -0.42, 0.87, ...]
```

Similar meanings produce vectors that are close together.

Embeddings allow us to perform **semantic search** instead of simple keyword matching.

---

## 5. nomic-embed-text

Our Ollama embedding model.

It is used for:

```text
Document chunks → vectors
User question  → vector
```

Then we compare the question vector with document vectors.

---

## 6. Vector Database

A vector database stores embeddings and allows similarity search.

Our vector database:

```text
ChromaDB
```

---

## 7. ChromaDB

ChromaDB is our persistent vector store.

It stores:

```text
ID
Document chunk
Embedding
Metadata
```

Example metadata:

```python
{
    "source": "manual.pdf",
    "chunk": 5,
    "file_hash": "..."
}
```

---

## 8. Document Ingestion

Ingestion converts source documents into text that the RAG system can process.

Current supported formats:

```text
.txt
.md
.pdf
```

Pipeline:

```text
Document
   ↓
Load
   ↓
Extract text
   ↓
Clean
   ↓
Chunk
```

---

## 9. pypdf

`pypdf` is used to extract text from PDF files.

Example:

```python
PdfReader(path)
```

PDF extraction quality depends on how the original PDF was created.

Scanned/image-only PDFs may require OCR.

---

## 10. Chunking

Large documents are divided into smaller pieces called **chunks**.

Current configuration:

```python
CHUNK_SIZE = 800
CHUNK_OVERLAP = 120
```

Chunking is necessary because sending an entire large document to the embedding model or LLM is inefficient.

---

## 11. Chunk Size

`CHUNK_SIZE` controls approximately how much text goes into each chunk.

Larger chunks:

* More context
* Fewer chunks
* Less embedding work
* Potentially less precise retrieval

Smaller chunks:

* More precise retrieval
* More chunks
* More embedding/storage work
* Can lose surrounding context

---

## 12. Chunk Overlap

`CHUNK_OVERLAP` controls how much text is shared between neighboring chunks.

Example:

```text
Chunk 1: 0 ───────── 800
                  ↓
Chunk 2:       680 ───────── 1480
```

With:

```text
CHUNK_SIZE = 800
CHUNK_OVERLAP = 120
```

there is approximately 120 characters of shared text.

Overlap helps preserve context at chunk boundaries.

---

## 13. Semantic Search

Semantic search looks for **meaning**, not just exact words.

Example:

Question:

```text
How can certificates be forged?
```

A document chunk containing:

```text
Fake academic certificates are difficult to detect.
```

can still be retrieved even though the exact words are different.

---

## 14. Retrieval

Retrieval is the process of finding the most relevant document chunks for a question.

Our pipeline:

```text
Question
   ↓
Question embedding
   ↓
ChromaDB similarity search
   ↓
Top K chunks
```

Current setting:

```python
TOP_K = 5
```

---

## 15. Context

The retrieved chunks are called the **context** given to the LLM.

Example:

```text
Question
+
Retrieved chunks
        ↓
     Llama 3.1
        ↓
      Answer
```

The LLM is instructed to answer using the supplied context.

---

## 16. Prompt

The prompt tells the LLM how to use the retrieved information.

Our basic rule:

```text
Answer using only the provided context.
If the answer is not in the context, say you don't know.
```

This reduces unsupported answers, although prompt instructions alone cannot completely prevent hallucinations.

---

## 17. Sources / Metadata

Each chunk stores metadata such as:

```text
source
chunk number
file hash
```

This allows the system to tell the user where the retrieved information came from.

Example:

```text
manual.pdf (chunk 12)
```

---

## 18. Streaming

Without streaming:

```text
LLM generates entire answer
        ↓
Python receives entire answer
        ↓
Answer appears
```

With streaming:

```text
LLM generates token
        ↓
Python receives token
        ↓
Display immediately
        ↓
Next token...
```

Streaming improves the perceived response speed.

---

## 19. Temperature

Temperature controls the randomness of LLM generation.

Lower temperature:

```text
More deterministic
More consistent
```

Higher temperature:

```text
More varied
More creative
```

**Temperature does NOT control streaming.**

Streaming controls how generated output is displayed.

---

## 20. Batch Embeddings

Embedding one chunk at a time causes unnecessary overhead:

```text
chunk → Ollama
chunk → Ollama
chunk → Ollama
...
```

Batching sends multiple chunks together:

```text
16 chunks
   ↓
Ollama
   ↓
16 embeddings
```

Current batch size:

```python
BATCH_SIZE = 16
```

This improves ingestion efficiency.

---

## 21. Incremental Indexing

The system should not re-embed documents that have not changed.

Our ingestion logic checks existing documents and skips unchanged files.

```text
New document       → Embed
Changed document   → Re-embed
Unchanged document → Skip
```

This is important when the document collection becomes large.

---

## 22. File Hashing

A SHA-256 hash is generated from each document.

Example:

```python
hashlib.sha256(path.read_bytes()).hexdigest()
```

If the document changes, its hash changes.

This lets us detect:

```text
Same hash    → unchanged
Different hash → changed
```

---

## 23. Current RAG Pipeline

Our current implementation:

```text
TXT / MD / PDF
      ↓
   Ingestion
      ↓
   Chunking
      ↓
nomic-embed-text
      ↓
   ChromaDB
      ↓
Question
      ↓
Question embedding
      ↓
ChromaDB retrieval
      ↓
Top 5 chunks
      ↓
Llama 3.1
      ↓
Streaming answer
      ↓
Sources
```

---

## 24. Current Technology Stack

| Technology       | Purpose                   |
| ---------------- | ------------------------- |
| Python           | Main programming language |
| Ollama           | Local model runtime       |
| Llama 3.1        | Answer generation         |
| nomic-embed-text | Embeddings                |
| ChromaDB         | Vector database           |
| pypdf            | PDF text extraction       |
| venv             | Python environment        |
| pip              | Package management        |

---

## 25. Important Lesson

We initially had a chunking bug where character-based `CHUNK_OVERLAP` was accidentally applied as a number of words.

This caused:

```text
Expected: ~51 chunks
Actual:   2561 chunks
```

The lesson:

> Always keep the unit of measurement consistent.

Our corrected implementation uses character-based chunking.

---

## 26. Current Configuration

```python
CHUNK_SIZE = 800
CHUNK_OVERLAP = 120
TOP_K = 5
BATCH_SIZE = 16
```

These are starting values, not final optimized values.

We will evaluate and tune them later based on retrieval quality.

---

## 27. Next Concepts

Coming later:

* LangChain
* Document loaders
* Text splitters
* Retrievers
* Prompt templates
* Reranking
* Hybrid search
* Streamlit
* Conversation memory
* RAG evaluation
* Agents
* Agent tools
* Tool calling
* Multi-document collections
* Production RAG architecture
