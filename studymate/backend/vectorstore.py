import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from config import settings

# Global embedder instance
_embedder = None

def get_embedder():
    """Get or create the embedder instance"""
    global _embedder
    if _embedder is None:
        _embedder = SentenceTransformer(settings.EMBEDDING_MODEL)
    return _embedder

def build_faiss_index(chunks):
    """Build FAISS index from chunks"""
    embedder = get_embedder()
    embeddings = embedder.encode(chunks, convert_to_numpy=True)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings.astype('float32'))
    return index, embeddings, chunks

def retrieve_chunks(question, index, chunks, embeddings, top_k=settings.TOP_K):
    """Retrieve most relevant chunks for a question"""
    embedder = get_embedder()
    q_embedding = embedder.encode([question], convert_to_numpy=True)
    distances, indices = index.search(q_embedding.astype('float32'), top_k)
    
    # Filter out invalid indices
    valid_indices = [i for i in indices[0] if i < len(chunks)]
    return [chunks[i] for i in valid_indices], valid_indices