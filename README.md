# Document Intelligence System — Multi-PDF RAG Pipeline

A production-grade multi-document Retrieval Augmented Generation (RAG) pipeline built from scratch. Query across multiple PDF documents using natural language and receive grounded, cited responses.

## Demo

> Upload multiple PDFs → ask questions in natural language → get answers with source citations

Built with Streamlit for the UI, Qdrant for vector storage, and Groq (LLaMA) for generation.

---

## Features

- **Multi-PDF ingestion** — upload and process multiple PDFs simultaneously
- **Semantic chunking** — intelligent document splitting that preserves context integrity
- **Hybrid retrieval** — combines dense semantic search with keyword-based retrieval for better accuracy
- **Source citations** — every response is grounded in retrieved chunks with references
- **Streamlit UI** — clean, interactive interface for natural language queries
- **Local embeddings** — uses Sentence Transformers (`all-mpnet-base-v2`) for privacy-preserving, API-free embedding

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Embedding Model | Sentence Transformers (`all-mpnet-base-v2`) |
| Vector Store | Qdrant |
| LLM | Groq (LLaMA 3) |
| Orchestration | LangChain |
| PDF Processing | PyMuPDF |
| UI | Streamlit |
| Language | Python |

---

## Project Structure

```
document_intelligence/
├── app/
│   ├── ingestion.py       # PDF loading and chunking
│   ├── embeddings.py      # Embedding model setup
│   ├── vector_store.py    # Qdrant vector store operations
│   ├── chain.py           # RAG chain with LangChain
│   └── ui.py              # Streamlit UI components
├── data/
│   └── documents/         # Place your PDFs here
├── main.py                # Entry point
├── ui.py                  # Main UI runner
├── requirements.txt       # Dependencies
└── .env                   # API keys (not committed)
```

---

## Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/spoorthikunch/document-intelligence.git
cd document-intelligence
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Set up environment variables
Create a `.env` file in the root directory:
```
GROQ_API_KEY=your_groq_api_key_here
```

### 4. Run the app
```bash
streamlit run ui.py
```

---

## How It Works

1. **Ingestion** — PDFs are loaded using PyMuPDF and split into semantically coherent chunks
2. **Embedding** — Each chunk is converted to a vector using `all-mpnet-base-v2` (runs locally, no API call needed)
3. **Storage** — Vectors are stored in Qdrant for fast similarity search
4. **Retrieval** — On query, hybrid search (semantic + keyword) retrieves the most relevant chunks
5. **Generation** — Retrieved chunks + query are sent to Groq's LLaMA model to generate a grounded response
6. **Citation** — Source document and chunk references are returned alongside the answer

---

## Why This Stack?

- **Qdrant over FAISS** — production-ready vector store with metadata filtering support
- **all-mpnet-base-v2** — higher quality embeddings than lighter models (MiniLM), no external API dependency, data stays local
- **Hybrid retrieval** — pure semantic search misses exact keyword matches; combining both improves retrieval accuracy
- **Groq** — fast inference for real-time response generation

---

## Author

**Spoorthi G Kunch**
[LinkedIn](https://linkedin.com/in/spoorthi-kunch-5a0464286) · [GitHub](https://github.com/spoorthikunch)
