# AI-Powered YouTube Assistant

An end-to-end **Retrieval-Augmented Generation (RAG)** system for
question answering over long-form YouTube videos.

The system extracts YouTube transcripts, processes and chunks
the content, generates semantic embeddings, stores them in
ChromaDB, retrieves relevant video content using semantic search,
and uses Gemini LLM to generate grounded answers with video
timestamp sources.

---

## System Architecture

```text
┌──────────────────────────────────────────────────────────────┐
│                         USER                                 │
│              YouTube URL + Natural Language Question         │
└────────────────────────────┬─────────────────────────────────┘
                             │
                             ▼
┌──────────────────────────────────────────────────────────────┐
│                     STREAMLIT UI                             │
│              Interactive User Interface                      │
└────────────────────────────┬─────────────────────────────────┘
                             │ HTTP
                             ▼
┌──────────────────────────────────────────────────────────────┐
│                    FASTAPI BACKEND                           │
│                                                              │
│       POST /process-video          POST /ask                 │
└───────────────┬──────────────────────────────┬───────────────┘
                │                              │
                ▼                              ▼
┌──────────────────────────┐       ┌──────────────────────────┐
│       INGESTION          │       │        RETRIEVAL         │
│                          │       │                          │
│ YouTube Transcript       │       │ Embed User Query         │
│ Timestamp Processing     │       │ Semantic Search          │
│ Recursive Chunking       │       │ Top-K Retrieval          │
│ Generate Embeddings      │       │ Video Filtering          │
│ Store in ChromaDB        │       │                          │
└────────────┬─────────────┘       └────────────┬─────────────┘
             │                                  │
             ▼                                  ▼
      ┌─────────────┐                    ┌─────────────┐
      │  Embedding  │                    │  ChromaDB   │
      │   Service   │                    │  Vector DB  │
      └─────────────┘                    └──────┬──────┘
                                                │
                                                ▼
                                         ┌─────────────┐
                                         │ Gemini LLM  │
                                         └──────┬──────┘
                                                │
                                                ▼
                                         ┌─────────────┐
                                         │   Answer +  │
                                         │  Timestamps │
                                         └─────────────┘
```

---

## Data Flow

### Video Ingestion

```text
YouTube URL
     ↓
Video ID Extraction
     ↓
Transcript Retrieval
     ↓
Timestamp Processing
     ↓
Recursive Text Chunking
     ↓
Embedding Generation
     ↓
ChromaDB
```

### Question Answering

```text
User Question
     ↓
Query Embedding
     ↓
ChromaDB Semantic Search
     ↓
Top-K Relevant Chunks
     ↓
RAG Prompt
     ↓
Gemini LLM
     ↓
Grounded Answer
     ↓
Video Timestamp Sources
```

---

## Project Structure

```text
youtube-rag-assistant/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── embeddings.py
├── indexer.py
├── llm.py
├── processor.py
├── rag.py
├── retriever.py
├── streamlit_app.py
├── transcript.py
├── vector_store.py
│
├── .gitignore
├── .env.example
├── requirements.txt
└── README.md
```

### File Responsibilities

| File               | Responsibility                                |
| ------------------ | --------------------------------------------- |
| `app/main.py`      | FastAPI application and API endpoints         |
| `transcript.py`    | YouTube transcript extraction                 |
| `processor.py`     | Transcript processing and chunking            |
| `embeddings.py`    | Text embedding generation                     |
| `vector_store.py`  | ChromaDB vector storage operations            |
| `retriever.py`     | Semantic search and relevant chunk retrieval  |
| `llm.py`           | Gemini LLM integration                        |
| `rag.py`           | RAG prompt construction and answer generation |
| `indexer.py`       | End-to-end video ingestion and indexing       |
| `streamlit_app.py` | Interactive Streamlit frontend                |

---

## Features

| #   | Feature                           | Description                                                     |
| --- | --------------------------------- | --------------------------------------------------------------- |
| 1   | **YouTube Transcript Extraction** | Retrieves available transcripts from YouTube videos             |
| 2   | **Timestamp-Aware Processing**    | Preserves video timestamps with transcript content              |
| 3   | **Recursive Chunking**            | Splits long transcripts into overlapping chunks                 |
| 4   | **Embeddings**                    | Converts transcript chunks into semantic vector representations |
| 5   | **Vector Storage**                | Stores embeddings, text and metadata in ChromaDB                |
| 6   | **Semantic Search**               | Retrieves relevant content based on query meaning               |
| 7   | **RAG Generation**                | Uses retrieved context to generate answers with Gemini          |
| 8   | **FastAPI Backend**               | Provides REST APIs for video processing and question answering  |
| 9   | **Streamlit Interface**           | Provides an interactive user-facing application                 |
| 10  | **Video Sources**                 | Returns timestamps associated with retrieved content            |

---

## RAG Pipeline

The system follows a two-stage Retrieval-Augmented Generation pipeline.

### Stage 1 — Indexing

```text
YouTube Video
     ↓
Transcript
     ↓
Timestamped Segments
     ↓
Recursive Chunking
     ↓
Embedding Model
     ↓
ChromaDB
```

### Stage 2 — Retrieval & Generation

```text
User Question
     ↓
Question Embedding
     ↓
Semantic Search
     ↓
Top-K Relevant Chunks
     ↓
Context Construction
     ↓
Gemini LLM
     ↓
Grounded Answer
```

---

## Tech Stack

| Component           | Technology             | Purpose                           |
| ------------------- | ---------------------- | --------------------------------- |
| **Language**        | Python                 | Application development           |
| **Frontend**        | Streamlit              | Interactive user interface        |
| **Backend**         | FastAPI                | REST API layer                    |
| **RAG Framework**   | LangChain              | Text splitting and RAG components |
| **LLM**             | Gemini                 | Answer generation                 |
| **Embeddings**      | Sentence Transformers  | Semantic vector representations   |
| **Vector Database** | ChromaDB               | Persistent vector storage         |
| **Transcript**      | YouTube Transcript API | YouTube transcript extraction     |
| **Server**          | Uvicorn                | FastAPI application server        |

---

## Quick Start

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>

cd youtube-rag-assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv mivenv
```

### 3. Activate the Virtual Environment

#### Windows

```bash
mivenv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

> Never commit your actual `.env` file or API key to GitHub.

### 6. Start the FastAPI Backend

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 7. Start the Streamlit Frontend

Open another terminal:

```bash
streamlit run streamlit_app.py
```

---

## API Endpoints

| Method | Endpoint         | Description                           |
| ------ | ---------------- | ------------------------------------- |
| `GET`  | `/`              | API status                            |
| `GET`  | `/health`        | Health check                          |
| `POST` | `/process-video` | Process and index a YouTube video     |
| `POST` | `/ask`           | Ask a question about an indexed video |

---

## API Examples

### Process a YouTube Video

```http
POST /process-video
```

Request:

```json
{
  "youtube_url": "https://www.youtube.com/watch?v=VIDEO_ID"
}
```

Example response:

```json
{
  "message": "Video processed successfully.",
  "video_id": "VIDEO_ID",
  "chunks_created": 42
}
```

### Ask a Question

```http
POST /ask
```

Request:

```json
{
  "video_id": "VIDEO_ID",
  "question": "What is RAG?"
}
```

Example response:

```json
{
  "answer": "RAG stands for Retrieval-Augmented Generation...",
  "sources": [
    {
      "start_time": 125.4,
      "end_time": 148.7
    }
  ]
}
```

---

## Hallucination Reduction

The system attempts to reduce unsupported responses by grounding Gemini's generation process in retrieved YouTube transcript content.

The RAG prompt instructs the model to:

1. Use the retrieved video context.
2. Answer using information available in the provided context.
3. Avoid relying on unrelated information.
4. State when the requested information cannot be found in the video.

```text
User Question
      ↓
Relevant Video Chunks
      ↓
RAG Context
      ↓
Gemini
      ↓
Grounded Answer
```

---

## Why RAG?

A long YouTube video can contain thousands of words, making it impractical to provide the entire transcript to an LLM for every question.

RAG solves this by separating the process into two stages:

**Retrieval:** Find the most relevant parts of the transcript.

**Generation:** Give those relevant parts to the LLM as context for generating the answer.

This reduces irrelevant context and helps ground responses in the actual video content.

---

## Future Improvements

- Clickable YouTube timestamp links
- Conversational memory
- Multilingual transcript support
- Hybrid keyword + semantic retrieval
- Improved retrieval evaluation
- Support for larger-scale video collections
- Cloud deployment of the FastAPI backend and Streamlit frontend

---

## Author

**Faiz Khan**

AI/ML • RAG • Backend Development
