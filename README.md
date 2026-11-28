# RAGYT 🚀

A Retrieval-Augmented Generation (RAG) application built with **LangChain**, **ChromaDB**, and **OpenRouter/OpenAI Embeddings**.

The project ingests documents, converts them into embeddings, stores them in a vector database, and retrieves relevant context to answer user questions using an LLM.

## Features

- Load documents from PDF, DOCX, TXT, and JSON files
- Split documents into semantic chunks
- Generate embeddings using OpenAI Embeddings via OpenRouter
- Store embeddings in ChromaDB
- Semantic similarity search
- Retrieval-Augmented Generation (RAG)
- Interactive chat interface

---

## Project Structure

```text
RAGYT/
│
├── app.py
├── chat.py
├── requirements.txt
├── README.md
├── .env
│
├── src/
│   └── ragyt/
│       ├── __init__.py
│       ├── loader.py
│       ├── embedding.py
│       ├── vectorStore.py
│       ├── search.py
│       └── llm.py
│
├── data/
│   └── vector_store/
│
└── TestData/
```

---

## Architecture

```text
Documents
    ↓
Document Loaders
(PyPDFLoader, Docx2TxtLoader, etc.)
    ↓
Chunking
(RecursiveCharacterTextSplitter)
    ↓
Embeddings
(OpenAI text-embedding-3-small)
    ↓
ChromaDB
(Vector Store)
    ↓
Retriever
    ↓
LLM
    ↓
Answer
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/anisha2408/RAGYT.git

cd RAGYT
```

### Create Virtual Environment

```bash
python -m venv .venv
```

Activate:

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / Mac**

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
```

---

## Index Documents

Place your documents inside the input data directory.

Run:

```bash
python app.py
```

Example output:

```text
Loading PDFs...
Pages loaded: 9
Chunks created: 30
Vector store created successfully!
```

---

## Query Documents

Run:

```bash
python chat.py
```

Example:

```text
Ask Question:
What is machine learning?

Answer:
Machine learning is a subset of artificial intelligence...
```


