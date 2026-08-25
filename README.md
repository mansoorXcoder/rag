# Personal Knowledge RAG Assistant

A personal AI-powered knowledge management and research assistant built using **RAG (Retrieval-Augmented Generation)** and a local LLM.

The system is designed to organize and understand different types of learning and research resources such as papers, articles, YouTube lectures, courses, books, notes, and other documents.

The goal is not just to build a chatbot that reads documents, but to build a **personal knowledge system** that can ingest, classify, organize, retrieve, explain, compare, and save useful knowledge.

---

## 1. Project Goals

The system should be able to:

* Store different types of learning/research resources.
* Automatically identify the type of resource.
* Extract and process content.
* Automatically generate metadata.
* Automatically classify topics and tags.
* Apply different processing rules to different resource types.
* Create searchable chunks and embeddings.
* Retrieve relevant information using RAG.
* Answer questions using a local LLM.
* Provide source information for answers.
* Maintain conversation history.
* Allow the user to explicitly save useful answers/conversations.
* Update the knowledge base when new resources are added.
* Support future resource types without redesigning the whole system.
* Keep the LLM layer replaceable.

---

# 2. High-Level Architecture

```text
                         ┌──────────────────┐
                         │      USER        │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │   CHAT / API     │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │  QUERY ENGINE    │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │    RETRIEVAL     │
                         │                  │
                         │ Vector Search    │
                         │ Keyword Search   │
                         │ Metadata Filter  │
                         └────────┬─────────┘
                                  │
                                  ▼
                            ┌────────────┐
                            │  RERANKER  │
                            └─────┬──────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │ CONTEXT BUILDER  │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │   LOCAL LLM      │
                         │ Ollama / Llama   │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │ ANSWER + SOURCES │
                         └────────┬─────────┘
                                  │
                                  ▼
                         ┌──────────────────┐
                         │  CONVERSATION    │
                         └────────┬─────────┘
                                  │
                         User: "Save this"
                                  │
                                  ▼
                         ┌──────────────────┐
                         │ SAVED KNOWLEDGE  │
                         └──────────────────┘
```

---

# 3. Resource Processing Pipeline

All resources enter through a common processing pipeline.

```text
Resource
   │
   ▼
Data Controller
   │
   ├── Paper
   ├── Article
   ├── YouTube
   ├── Course
   ├── Book
   ├── Note
   └── Other
   │
   ▼
Content Extraction
   │
   ▼
Cleaning
   │
   ▼
Chunking
   │
   ▼
Type-Specific Rules
   │
   ▼
Metadata Generation
   │
   ▼
Topic / Tag Classification
   │
   ▼
Embeddings
   │
   ▼
Index
   │
   ▼
READY
```

---

# 4. Folder Structure

```text
project/
│
├── 01_resources/
│   ├── papers/
│   ├── articles/
│   ├── youtube/
│   ├── courses/
│   ├── books/
│   └── notes/
│
├── 02_data/
│   ├── metadata/
│   │   ├── paper_metadata.json
│   │   ├── article_metadata.json
│   │   ├── youtube_metadata.json
│   │   ├── course_metadata.json
│   │   ├── book_metadata.json
│   │   └── notes_metadata.json
│   │
│   ├── index/
│   │
│   ├── chunks/
│   │
│   ├── embeddings/
│   │
│   ├── conversations/
│   │
│   └── saved/
│
├── 03_code/
│   ├── ingestion/
│   ├── extraction/
│   ├── cleaning/
│   ├── chunking/
│   ├── tagging/
│   ├── metadata/
│   ├── indexing/
│   ├── retrieval/
│   ├── generation/
│   ├── conversation/
│   └── evaluation/
│
├── 04_app/
│   ├── backend/
│   └── frontend/
│
├── 05_rules/
│   ├── paper_rules/
│   ├── article_rules/
│   ├── youtube_rules/
│   ├── course_rules/
│   ├── tagging_rules/
│   ├── qa_rules/
│   └── coding_rules.md
│
├── 06_stages/
│   ├── data_controller/
│   ├── metadata_updater/
│   ├── index_updater/
│   ├── qa/
│   ├── conversation/
│   └── pipeline_controller/
│
└── README.md
```

---

# 5. Resource Organization

Resources are physically organized by **resource type**, not by topic.

Example:

```text
papers/
    paper1.pdf
    paper2.pdf
    paper3.pdf
```

There is no requirement to manually create:

```text
papers/AI/
papers/ML/
papers/DL/
```

Topic classification is handled automatically during processing.

For example:

```text
paper.pdf
    ↓
LLM / classifier
    ↓
Type: Paper
Topics: AI, NLP, Deep Learning
Tags: Transformer, Attention
```

This keeps the resource directory simple while allowing flexible classification.

---

# 6. Document IDs

Every resource receives a unique document ID.

Examples:

```text
PAPER-0001
PAPER-0002

ARTICLE-0001

YT-0001

COURSE-0001

BOOK-0001

NOTE-0001
```

The document ID connects:

```text
Resource
   ↓
Metadata
   ↓
Chunks
   ↓
Embeddings
   ↓
Index
   ↓
Retrieved Context
```

The ID must remain stable throughout the lifetime of the resource.

---

# 7. Metadata System

Metadata is separated by resource type.

```text
02_data/metadata/

paper_metadata.json
article_metadata.json
youtube_metadata.json
course_metadata.json
...
```

This prevents one massive metadata file from becoming unnecessarily difficult to manage.

Metadata should contain structured information rather than the complete document content.

Example:

```json
{
  "document_id": "PAPER-0001",
  "type": "paper",
  "title": "Example Paper",
  "authors": [],
  "year": 2025,
  "topics": ["AI", "NLP"],
  "tags": ["transformer", "attention"],
  "source": "01_resources/papers/example.pdf",
  "status": "indexed"
}
```

The actual content is stored separately as chunks.

---

# 8. Type-Specific Rules

Different resources require different extraction strategies.

## Papers

The paper pipeline should identify information such as:

* Research problem
* Research question
* Motivation
* Research gap
* Methodology
* Dataset
* Experiments
* Results
* Contributions
* Limitations
* Future work
* Important concepts
* Important equations
* Key findings

The system should understand **what the paper is trying to contribute**, not only summarize the paper.

---

## Articles

The article pipeline can extract:

* Title
* Author
* Publication
* Date
* Topic
* Main claim
* Key arguments
* Supporting information
* Important points
* Conclusion
* References

---

## YouTube

YouTube resources are link-based.

The system may use:

* URL
* Title
* Channel
* Transcript, if available
* User-provided summary
* Extracted topics
* Key concepts
* Important points
* Examples
* Tags

The system must not assume that it has access to the full video when only a summary is provided.

---

## Courses

Course resources can contain:

* Course name
* Instructor
* Topics
* Lessons
* Concepts
* Prerequisites
* Difficulty
* Key learning points

---

# 9. RAG System

The initial RAG pipeline is:

```text
User Question
      ↓
Query Processing
      ↓
Retrieval
      ↓
Relevant Chunks
      ↓
Context Building
      ↓
Local LLM
      ↓
Answer
```

The retrieval layer can eventually support:

* Semantic/vector search
* Keyword search
* Metadata filtering
* Hybrid retrieval
* Reranking
* Query rewriting

The system should prefer relevant and trustworthy source material rather than blindly returning the nearest chunks.

---

# 10. Local LLM

The initial LLM is:

```text
Ollama
   ↓
Llama 3.1
```

The project is designed so that the LLM provider can be changed later.

The rest of the system should not directly depend on Ollama-specific implementation details.

Future providers/models may be added without redesigning the RAG architecture.

---

# 11. Conversation System

Conversations are stored separately from the main knowledge base.

```text
02_data/
├── conversations/
└── saved/
```

### Conversations

Conversation history stores:

* User messages
* Assistant responses
* Timestamp
* Session ID
* Referenced documents
* Relevant metadata

### Saved Knowledge

The user can explicitly save useful information.

Example:

```text
User:
Explain the difference between RAG and fine-tuning.

Assistant:
...

User:
Save this.
```

The selected content is stored separately as saved knowledge.

Saved content may later be indexed and made available to RAG, depending on the system configuration.

---

# 12. Data Controller

The Data Controller is responsible for determining which processing pipeline should handle a resource.

```text
Input
  ↓
Data Controller
  ↓
Paper Pipeline
Article Pipeline
YouTube Pipeline
Course Pipeline
Book Pipeline
Note Pipeline
...
```

The controller should allow new resource types to be added without changing the entire system.

---

# 13. Metadata Updater

When a new resource is added:

```text
New Resource
     ↓
Process
     ↓
Generate Metadata
     ↓
Update Appropriate Metadata File
```

Example:

```text
New paper
    ↓
paper_metadata.json
```

The updater should also handle resource updates and re-processing.

---

# 14. Index Updater

When new or updated content is processed:

```text
Resource
   ↓
Chunks
   ↓
Embeddings
   ↓
Index Update
```

The index should remain synchronized with the resource and metadata.

---

# 15. Processing States

Resources should have processing states such as:

```text
DISCOVERED
    ↓
INGESTED
    ↓
EXTRACTED
    ↓
CLEANED
    ↓
CHUNKED
    ↓
TAGGED
    ↓
EMBEDDED
    ↓
INDEXED
    ↓
READY
```

If processing fails:

```text
FAILED
```

The system should record useful error information and allow retrying.

---

# 16. Source Grounding

Answers should be grounded in retrieved resources whenever possible.

The assistant should provide source information such as:

```text
Source:
PAPER-0001
Section: Methodology
Chunk: 12
```

This helps the user verify the answer and reduces hallucination risk.

---

# 17. Evaluation

The project includes an evaluation system.

Evaluation should measure:

* Retrieval accuracy
* Answer correctness
* Citation correctness
* Context relevance
* Hallucination rate
* Response latency
* Token/resource usage

Example evaluation question:

```text
Question:
What research gap does PAPER-0001 identify?

Expected source:
PAPER-0001
```

The evaluation dataset should grow as the knowledge base grows.

---

# 18. Version Tracking

Processed data should record relevant versions.

Examples:

```text
parser_version
rule_version
embedding_model
llm_model
processed_at
```

This allows the system to understand how a piece of metadata or index data was generated.

If processing rules change, resources can be reprocessed safely.

---

# 19. Coding Rules

The coding assistants used during development should follow these principles:

* Keep implementations simple.
* Avoid unnecessary code.
* Prefer clean and optimized logic.
* Consider time complexity.
* Consider space complexity.
* Avoid unnecessary abstractions.
* Avoid duplicate code.
* Reuse existing project components.
* Follow the existing architecture.
* Avoid unnecessary dependencies.
* Do not rewrite working code without a reason.
* Preserve compatibility when modifying existing features.
* Use appropriate error handling.
* Prioritize maintainability.
* Do not sacrifice readability simply to reduce line count.

The goal is:

> **Simple + clean + efficient code, not simply the shortest code possible.**

---

# 20. Development Stages

## Stage 1 — Basic RAG

```text
PDF
 ↓
Extract
 ↓
Chunk
 ↓
Embedding
 ↓
Vector Search
 ↓
LLM
 ↓
Q&A
```

## Stage 2 — Multiple Resource Types

Add:

```text
Papers
Articles
YouTube
Courses
Books
Notes
```

## Stage 3 — Metadata and Rules

Add:

```text
Automatic tagging
Topic classification
Summaries
Paper research-gap extraction
Type-specific processing
```

## Stage 4 — Advanced Retrieval

Add:

```text
Hybrid search
Metadata filtering
Reranking
Query rewriting
```

## Stage 5 — Conversation

Add:

```text
Conversation history
Follow-up questions
Saved knowledge
Session management
```

## Stage 6 — Evaluation

Add:

```text
Evaluation dataset
Retrieval metrics
Answer metrics
Citation testing
Hallucination testing
```

## Stage 7 — Application

Add:

```text
Backend
Frontend
Chat interface
Resource management
Search interface
Saved knowledge interface
```

---

# 21. Design Principles

The project follows these principles:

### Separation of concerns

Resource storage, processing, retrieval, LLM generation, conversations, and UI should remain separate.

### Modular design

Each major feature should be independently replaceable.

### LLM independence

The architecture should not depend permanently on one model.

### Resource-type awareness

Different resources should have different extraction and understanding rules.

### Source-grounded answers

The system should prefer evidence from the knowledge base.

### Explicit user control

The user decides what should become saved knowledge.

### Incremental updates

Adding one new resource should not require rebuilding the entire knowledge base unnecessarily.

### Maintainability

The system should remain understandable as the number of resources and features grows.

---

# 22. Future Features

Potential future features include:

* Advanced hybrid retrieval
* Cross-document comparison
* Research-paper comparison
* Knowledge graphs
* Automatic prerequisite detection
* Learning-path generation
* Topic relationship graphs
* Automatic question generation
* Flashcards
* Study plans
* Spaced repetition
* Document recommendation
* "What should I learn next?"
* Research-gap discovery across multiple papers
* Automatic duplicate detection
* Resource quality scoring
* Web-based resource ingestion
* Multi-user support

These are future possibilities and are not required for the initial implementation.

---

# 23. Core Project Philosophy

The project should evolve from:

```text
Document Chatbot
```

into:

```text
Personal Knowledge System
```

The system should understand:

```text
What do I have?
        ↓
What is it about?
        ↓
What is important?
        ↓
How is it related to other resources?
        ↓
What did I ask before?
        ↓
What did I explicitly save?
        ↓
What can I learn from it?
```

The final goal is a personal research and learning assistant that can continuously grow as new knowledge is added.
