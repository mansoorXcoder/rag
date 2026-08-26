# Simple RAG

A local Retrieval-Augmented Generation (RAG) system built with Python, Ollama, ChromaDB, and Llama 3.1.

## Project

**Location**

`P:\Documents\Git\rag\simple-rag`

**Current models**

* LLM: `llama3.1`
* Embedding: `nomic-embed-text`

## Architecture

```text
Documents
   │
   ├── TXT
   ├── MD
   └── PDF
        │
        ▼
    Ingestion
        │
        ▼
     Chunking
        │
        ▼
 Ollama Embeddings
        │
        ▼
    ChromaDB
        │
        ▼
    Retrieval
        │
        ▼
    Llama 3.1
        │
        ▼
 Answer + Sources
```

## Current Project Structure

```text
simple-rag/
├── .venv/
├── chroma_db/
├── documents/
├── config.py
├── ingest.py
├── rag.py
├── requirements.txt
├── README.md
└── learn.md
```

## Completed

* [x] Python virtual environment with `.venv`
* [x] Dependency management with `requirements.txt`
* [x] Central configuration in `config.py`
* [x] TXT document loading
* [x] Markdown document loading
* [x] PDF text extraction using `pypdf`
* [x] Text chunking
* [x] Configurable chunk size
* [x] Configurable chunk overlap
* [x] Ollama embedding integration
* [x] `nomic-embed-text` embeddings
* [x] ChromaDB persistent vector storage
* [x] Batch embedding
* [x] Incremental document indexing
* [x] File hashing to skip unchanged documents
* [x] Semantic retrieval
* [x] Llama 3.1 integration
* [x] Context-based prompting
* [x] Source/chunk metadata
* [x] Streaming LLM responses
* [x] Basic terminal chat interface

## Current Configuration

```python
CHUNK_SIZE = 800
CHUNK_OVERLAP = 120
TOP_K = 5
```

## TODO

### RAG Core

* [ ] Improve chunking strategy
* [ ] Add better text cleaning
* [ ] Improve retrieval quality
* [ ] Add similarity score handling
* [ ] Add source-aware context formatting
* [ ] Improve prompt design
* [ ] Handle "I don't know" cases better
* [ ] Add retrieval evaluation
* [ ] Add RAG test questions

### Document Processing

* [ ] Better PDF extraction
* [ ] Preserve document/page metadata
* [ ] Add page numbers to PDF sources
* [ ] Support more document formats
* [ ] Detect duplicate documents

### LangChain

* [ ] Introduce LangChain
* [ ] Replace custom retrieval pipeline where useful
* [ ] Compare custom RAG vs LangChain RAG
* [ ] Add LangChain retrievers
* [ ] Add prompt templates

### UI

* [ ] Build Streamlit interface
* [ ] File upload
* [ ] Chat interface
* [ ] Source display
* [ ] Document management
* [ ] Clear chat
* [ ] Re-index documents

### Memory

* [ ] Conversation history
* [ ] Context-aware follow-up questions
* [ ] Session management

### Agent

* [ ] Introduce agent architecture
* [ ] Create RAG search tool
* [ ] Create document tools
* [ ] Add tool selection
* [ ] Add agent memory
* [ ] Test agent vs normal RAG

### Production

* [ ] Logging
* [ ] Error handling
* [ ] Configuration cleanup
* [ ] Environment configuration
* [ ] GitHub cleanup
* [ ] Proper `.gitignore`
* [ ] Documentation
* [ ] Tests
* [ ] Performance optimization
* [ ] RAG evaluation
* [ ] Docker support

## Development Roadmap

```text
Phase 1  → Document ingestion             [DONE]
Phase 2  → Chunking                       [DONE]
Phase 3  → Embeddings                     [DONE]
Phase 4  → ChromaDB                       [DONE]
Phase 5  → Basic retrieval                [DONE]
Phase 6  → Llama 3.1 RAG                  [DONE]
Phase 7  → Streaming responses            [DONE]

Phase 8  → Retrieval improvements         [TODO]
Phase 9  → LangChain                      [TODO]
Phase 10 → Streamlit UI                   [TODO]
Phase 11 → Conversation memory            [TODO]
Phase 12 → Agent                          [TODO]
Phase 13 → Evaluation                     [TODO]
Phase 14 → Production cleanup             [TODO]
```

## Notes

This project is intentionally being built incrementally.

The first implementation uses direct Python libraries instead of LangChain so the underlying RAG pipeline is understood before introducing higher-level frameworks.
