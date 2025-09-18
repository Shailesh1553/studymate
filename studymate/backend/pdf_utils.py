import fitz  # PyMuPDF
import re
from config import settings

def extract_text_from_pdf(pdf_file):
    """Extract text from PDF using PyMuPDF"""
    doc = fitz.open(stream=pdf_file.read(), filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text("text")
    return text

def chunk_text(text, chunk_size=settings.CHUNK_SIZE, overlap=settings.CHUNK_OVERLAP):
    """Split text into overlapping chunks"""
    # Clean the text first
    text = re.sub(r'\s+', ' ', text).strip()
    
    words = text.split()
    chunks, start = [], 0
    
    while start < len(words):
        end = min(start + chunk_size, len(words))
        chunks.append(" ".join(words[start:end]))
        start += chunk_size - overlap
    
    return chunks