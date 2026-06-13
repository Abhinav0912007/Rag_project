# Rag_project
# 📄 RAG-Based Document Question Answering System using Mistral AI & ChromaDB

## Overview

This project implements a **Retrieval-Augmented Generation (RAG)** system that allows users to interact with documents through natural language queries. The application leverages **Mistral AI** for answer generation and **ChromaDB** as the vector database for efficient semantic search and retrieval.

By combining document retrieval with large language model capabilities, the system generates accurate, context-aware responses grounded in the uploaded documents.

---

## Features

* Document upload and processing
* PDF and text document support
* Intelligent text chunking
* Embedding generation for semantic search
* Vector storage using ChromaDB
* Context retrieval based on user queries
* Answer generation using Mistral AI
* Reduced hallucinations through retrieval grounding
* Scalable and efficient document search

---

## Tech Stack

* Python
* Mistral AI
* LangChain
* ChromaDB
* Sentence Transformers / Hugging Face Embeddings
* Streamlit
* PyPDF2 / PDFPlumber
* dotenv

---

## System Architecture

```text
User Uploads Document
          │
          ▼
    Text Extraction
          │
          ▼
      Chunking
          │
          ▼
 Embedding Generation
          │
          ▼
       ChromaDB
   (Vector Storage)
          │
          ▼
      User Query
          │
          ▼
 Similarity Search
          │
          ▼
 Relevant Chunks
          │
          ▼
      Mistral AI
          │
          ▼
   Generated Answer
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/your-username/rag-mistral-chromadb.git
cd rag-mistral-chromadb
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file:

```env
MISTRAL_API_KEY=your_mistral_api_key
```

---

## How It Works

### 1. Document Loading

The system loads and extracts text from uploaded documents.

### 2. Text Chunking

Large documents are divided into smaller chunks for better retrieval performance.

### 3. Embedding Creation

Each chunk is converted into vector embeddings using an embedding model.

### 4. Storage in ChromaDB

Embeddings are stored in ChromaDB for fast similarity search.

### 5. Query Processing

When a user asks a question, the query is embedded and searched against stored vectors.

### 6. Context Retrieval

The most relevant document chunks are retrieved from ChromaDB.

### 7. Response Generation

Retrieved context is sent to Mistral AI, which generates an accurate answer based on the document content.

---

## Project Structure

```text
project/
│
├── app.py
├── requirements.txt
├── .env
├── chroma_db/
├── data/
├── utils/
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   └── retriever.py
│
└── README.md
```

---

## Sample Query

**Question:**

```
What are the main objectives mentioned in the document?
```

**Answer:**

```
Based on the retrieved document context, the main objectives are improving operational efficiency, reducing costs, and enhancing customer satisfaction.
```

---

## Future Improvements

* Multi-document querying
* Metadata filtering
* Conversational memory
* Source citations
* Hybrid search (keyword + vector search)
* Document summarization
* Support for additional LLMs

---

## Conclusion

This project demonstrates a powerful RAG pipeline using **Mistral AI** and **ChromaDB**. The combination of semantic retrieval and generative AI enables users to extract meaningful insights from documents through natural language interactions while ensuring responses remain grounded in the source content.
