import io
import uuid
from datetime import datetime
from typing import Dict, List, Optional

import numpy as np
import faiss
import requests
import PyPDF2

from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer

app = FastAPI(title="Document QA API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Loaded once when the server starts
embedding_model: Optional[SentenceTransformer] = None


@app.on_event("startup")
def load_model():
    global embedding_model
    print("Loading embedding model...")
    embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
    print("Model loaded.")


# Each session holds its own PDF chunks, FAISS index, and chat history
sessions: Dict[str, dict] = {}


def get_session(session_id: str) -> dict:
    session = sessions.get(session_id)
    if session is None:
        raise HTTPException(status_code=404, detail="Session not found.")
    return session


def extract_text_from_pdf(file_bytes: bytes) -> str:
    text = ""
    reader = PyPDF2.PdfReader(io.BytesIO(file_bytes))
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text


def split_into_chunks(text: str, chunk_size: int = 500, overlap: int = 100) -> List[str]:
    chunks = []
    start = 0
    while start < len(text):
        chunk = text[start:start + chunk_size]
        if chunk.strip():
            chunks.append(chunk)
        start += chunk_size - overlap
    return chunks


def build_index(chunks: List[str]):
    embeddings = embedding_model.encode(chunks)
    embeddings = np.array(embeddings).astype("float32")
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)
    return index


def search_chunks(question: str, chunks: List[str], index, top_k: int = 3) -> List[str]:
    question_vec = embedding_model.encode([question])
    question_vec = np.array(question_vec).astype("float32")
    _, indices = index.search(question_vec, top_k)
    return [chunks[i] for i in indices[0] if 0 <= i < len(chunks)]


def ask_llm(question: str, context: str) -> str:
    prompt = f"""Answer the question using only the context below.
If the answer isn't in the context, say so.

Context:
{context}

Question:
{question}

Answer:
"""
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": "llama3", "prompt": prompt, "stream": False},
            timeout=120,
        )
        response.raise_for_status()
        return response.json()["response"]
    except requests.exceptions.ConnectionError:
        return "Ollama is not running. Start it with: ollama run llama3"
    except Exception as e:
        return f"Error: {e}"


class ChatRequest(BaseModel):
    session_id: str
    question: str
    top_k: int = 3


@app.get("/health")
def health_check():
    return {"status": "ok", "embedding_model_loaded": embedding_model is not None}


@app.post("/session/new")
def create_session():
    session_id = str(uuid.uuid4())
    sessions[session_id] = {"filename": None, "chunks": [], "index": None, "history": []}
    return {"session_id": session_id}


@app.post("/upload")
async def upload_pdf(session_id: str = Form(...), file: UploadFile = File(...)):
    session = get_session(session_id)

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    file_bytes = await file.read()
    text = extract_text_from_pdf(file_bytes)

    if not text.strip():
        raise HTTPException(status_code=400, detail="No readable text found in this PDF.")

    chunks = split_into_chunks(text)
    session["filename"] = file.filename
    session["chunks"] = chunks
    session["index"] = build_index(chunks)

    return {"filename": file.filename, "total_chunks": len(chunks)}


@app.post("/chat")
def chat(request: ChatRequest):
    session = get_session(request.session_id)

    if session["index"] is None:
        raise HTTPException(status_code=400, detail="Upload a PDF first.")

    relevant_chunks = search_chunks(request.question, session["chunks"], session["index"], request.top_k)
    context = "\n\n".join(relevant_chunks)
    answer = ask_llm(request.question, context)

    now = datetime.now().isoformat()
    session["history"].append({"role": "user", "content": request.question, "time": now})
    session["history"].append({"role": "assistant", "content": answer, "time": now})

    return {"answer": answer, "retrieved_context": relevant_chunks}


@app.get("/chat/{session_id}/history")
def get_history(session_id: str):
    session = get_session(session_id)
    return session["history"]


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)