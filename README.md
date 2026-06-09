# AI Knowledge Base Chatbot (RAG)

## Overview

This project is a Retrieval-Augmented Generation (RAG) chatbot built using:

* Google Gemini 2.5 Flash
* LangChain
* FAISS Vector Database
* Sentence Transformers
* Flask Web Framework

The chatbot retrieves relevant information from a custom knowledge base and uses Gemini to generate accurate responses based on the retrieved context.

---

## Features

✅ Retrieval-Augmented Generation (RAG)

✅ Semantic Search using FAISS

✅ Google Gemini 2.5 Flash Integration

✅ Session-Based Chat Memory

✅ Custom Knowledge Base Support

✅ Flask Web Application

✅ Context-Aware Responses

✅ Easy Deployment

---

## Project Architecture

```text
User Query
     │
     ▼
FAISS Retriever
     │
     ▼
Relevant Chunks Retrieved
     │
     ▼
Prompt Construction
     │
     ▼
Gemini 2.5 Flash
     │
     ▼
Generated Response
     │
     ▼
User
```

---

## Technologies Used

| Technology            | Purpose               |
| --------------------- | --------------------- |
| Python                | Programming Language  |
| Flask                 | Web Application       |
| LangChain             | RAG Pipeline          |
| Gemini 2.5 Flash      | Large Language Model  |
| FAISS                 | Vector Database       |
| Sentence Transformers | Embedding Generation  |
| HuggingFace           | Embedding Models      |
| dotenv                | Environment Variables |

---

## Project Structure

```text
project/
│
├── chatbot/
│   ├── chain.py
│   ├── loader.py
│   ├── splitter.py
│   ├── embeddings.py
│   └── retriever.py
│
├── Data/
│   └── knowledge_base.txt
│
├── vectorstore/
│
├── templates/
│   └── index.html
│
├── app.py
├── create_vectorstore.py
├── requirements.txt
├── .env
└── README.md
```

---

## How It Works

### Step 1: Load Documents

Documents are loaded from a text file.

```python
documents = load_documents("Data/knowledge_base.txt")
```

---

### Step 2: Split Documents

The text is divided into smaller chunks.

```python
chunks = split_documents(documents)
```

Configuration:

```python
chunk_size = 500
chunk_overlap = 100
```

---

### Step 3: Create Embeddings

Embeddings are generated using:

```python
sentence-transformers/all-MiniLM-L6-v2
```

```python
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
```

---

### Step 4: Create FAISS Vector Store

```python
vectorstore = FAISS.from_documents(
    chunks,
    embeddings
)
```

The vector database is saved locally:

```python
vectorstore.save_local("vectorstore")
```

---

### Step 5: Retrieve Relevant Context

When a user asks a question:

```python
docs = retriever.invoke(query)
```

Top 4 most relevant chunks are retrieved.

```python
search_kwargs={"k": 4}
```

---

### Step 6: Generate Response with Gemini

Retrieved context and chat history are added to the prompt.

```python
response = client.models.generate_content(
    model="models/gemini-2.5-flash",
    contents=prompt
)
```

---

## Session Memory

The chatbot stores conversation history during runtime.

```python
user_sessions = {}
```

Each user gets an individual chat session:

```python
session_id = data.get(
    "session_id",
    "default"
)
```

Recent messages are included in the prompt for contextual responses.

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/rag-chatbot.git

cd rag-chatbot
```

---

### Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=your_google_api_key
```

---

## Create Vector Database

Before running the chatbot, create the vector store:

```bash
python create_vectorstore.py
```

Expected output:

```text
[STEP 1] Loading documents...
[SUCCESS] Documents loaded

[STEP 2] Splitting documents...
[SUCCESS] Chunks created

[STEP 3] Creating vector database...
[SUCCESS] Vector database created successfully!
```

---

## Run Flask Application

```bash
python app.py
```

Server starts at:

```text
http://127.0.0.1:5000
```

---

## API Endpoint

### POST /chat

Request:

```json
{
    "message": "What is AI?",
    "session_id": "user1"
}
```

Response:

```json
{
    "response": "Artificial Intelligence is..."
}
```

---

## Model Used

### Embedding Model

```text
sentence-transformers/all-MiniLM-L6-v2
```

### LLM

```text
Gemini 2.5 Flash
```

---

## Security Improvements

Current Version:

* API key stored in `.env`
* Input validation enabled
* Error handling implemented

Future Improvements:

* Authentication
* User database
* Persistent chat memory
* Rate limiting
* Docker deployment

---

## Future Enhancements

* PDF Knowledge Base Support
* Multiple Document Upload
* Conversation History Database
* Streamlit Frontend
* Voice Assistant Integration
* Hybrid Search (Keyword + Semantic)
* Deployment on AWS/Azure/GCP

---

## Requirements

Major Libraries:

```text
Flask
LangChain
FAISS
Sentence Transformers
Google GenAI
HuggingFace
python-dotenv
scikit-learn
torch
```

Install all dependencies using:

```bash
pip install -r requirements.txt
```

---

## Author

Muhammad Huzaifa

AI Engineer | Machine Learning | Deep Learning | Generative AI

---

## License

This project is licensed under the MIT License.
