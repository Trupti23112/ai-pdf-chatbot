import os
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter

def extract_text_from_pdf(pdf_path: str) -> str:
    """Extract all text from a PDF file."""
    reader = PdfReader(pdf_path)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"
    return text

def chunk_text(text: str) -> list:
    """Split text into smaller chunks for embedding."""
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    return splitter.split_text(text)

def process_pdf(pdf_path: str) -> list:
    """Extract and chunk text from a PDF."""
    text = extract_text_from_pdf(pdf_path)
    if not text.strip():
        raise ValueError("No text found in PDF.")
    chunks = chunk_text(text)
    return chunks