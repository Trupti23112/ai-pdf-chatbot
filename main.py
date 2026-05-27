import os
import shutil
import uuid
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from fastapi.responses import HTMLResponse

from pdf_processor import process_pdf
from vector_store import store_chunks, retrieve_context, delete_pdf
from chat_engine import chat_with_pdf, clear_history

# Initialize FastAPI app
app = FastAPI(title="AI PDF Chatbot")

# Allow frontend to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Store uploaded PDF info
pdf_store = {}

# Request model for chat
class ChatRequest(BaseModel):
    pdf_id: str
    question: str

# ── Routes ──────────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
@app.get("/app", response_class=HTMLResponse)
async def serve_ui():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.get("/api")
def home():
    return {"message": "AI PDF Chatbot is running!"}

@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    """Upload a PDF and process it."""
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files allowed.")

    # Save file
    pdf_id = str(uuid.uuid4())
    pdf_path = f"uploads/{pdf_id}.pdf"
    with open(pdf_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    # Process and store chunks
    try:
        chunks = process_pdf(pdf_path)
        store_chunks(pdf_id, chunks)
        pdf_store[pdf_id] = {
            "filename": file.filename,
            "path": pdf_path,
            "chunks": len(chunks)
        }
    except Exception as e:
        os.remove(pdf_path)
        raise HTTPException(status_code=500, detail=str(e))

    return {
        "pdf_id": pdf_id,
        "filename": file.filename,
        "chunks": len(chunks),
        "message": "PDF uploaded and processed successfully!"
    }

@app.post("/chat")
async def chat(request: ChatRequest):
    """Chat with an uploaded PDF."""
    if request.pdf_id not in pdf_store:
        raise HTTPException(status_code=404, detail="PDF not found.")

    context = retrieve_context(request.pdf_id, request.question)
    answer = chat_with_pdf(request.pdf_id, request.question, context)

    return {"answer": answer}

@app.get("/pdfs")
def list_pdfs():
    """List all uploaded PDFs."""
    return {"pdfs": [
        {"pdf_id": k, "filename": v["filename"], "chunks": v["chunks"]}
        for k, v in pdf_store.items()
    ]}

@app.delete("/pdf/{pdf_id}")
def remove_pdf(pdf_id: str):
    """Delete a PDF and its data."""
    if pdf_id not in pdf_store:
        raise HTTPException(status_code=404, detail="PDF not found.")

    os.remove(pdf_store[pdf_id]["path"])
    delete_pdf(pdf_id)
    clear_history(pdf_id)
    del pdf_store[pdf_id]

    return {"message": "PDF deleted successfully."}