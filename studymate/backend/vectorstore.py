# backend/vectorstore.py

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from config import settings

# Load embedder once
embedder = SentenceTransformer(settings.EMBEDDING_MODEL)

def build_faiss_index(chunks):
    """Build FAISS index from chunks"""
    embeddings = embedder.encode(chunks, convert_to_numpy=True)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings)
    return index, embeddings, chunks

def retrieve_chunks(question, index, chunks, embeddings, top_k=settings.TOP_K):
    """Retrieve most relevant chunks for a question"""
    q_embedding = embedder.encode([question], convert_to_numpy=True)
    distances, indices = index.search(q_embedding, top_k)
    return [chunks[i] for i in indices[0]]
