from backend.pdf_utils import extract_text_from_pdf, chunk_text
from backend.vectorstore import build_faiss_index
from backend.qa_pipeline import generate_answer
from frontend.ui import render_ui

def process_pdf(pdf_file):
    """Process uploaded PDF file"""
    raw_text = extract_text_from_pdf(pdf_file)
    chunks = chunk_text(raw_text)
    index, embeddings, chunks = build_faiss_index(chunks)
    return index, embeddings, chunks

def ask_question(question, index, chunks, embeddings):
    """Generate answer for a question"""
    return generate_answer(question, index, chunks, embeddings)

if __name__ == "__main__":
    render_ui(process_pdf, ask_question)