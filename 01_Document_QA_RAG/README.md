# Document QA Chatbot

Upload a PDF and ask questions about it. Uses FAISS for retrieval and Llama3 (via Ollama) to answer using only the PDF's content.

## How it works

1. Upload a PDF - it gets split into chunks and turned into embeddings
2. FAISS finds the chunks most relevant to your question
3. Those chunks + your question are sent to Llama3, which answers using only that context

## Files

- `main.py` - FastAPI backend (upload, chat, health endpoints)
- `index.html` - simple chat UI

## Setup

1. Install Ollama and pull the model:
```bash
ollama pull llama3
ollama run llama3
```

2. Install dependencies:
```bash
pip install fastapi uvicorn python-multipart PyPDF2 sentence-transformers faiss-cpu requests
```

3. Run the backend:
```bash
uvicorn main:app --reload
```

4. Open `index.html` in your browser.

## API endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | /health | Check backend is running |
| POST | /session/new | Create a chat session |
| POST | /upload | Upload a PDF |
| POST | /chat | Ask a question |
| GET | /chat/{id}/history | Get chat history |

## Notes

Sessions and chat history are stored in memory, so they reset if the server restarts.