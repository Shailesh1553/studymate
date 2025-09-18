from backend.vectorstore import retrieve_chunks
from backend.llm import query_ollama

def generate_answer(question, index, chunks, embeddings):
    """Retrieve context chunks and generate answer"""
    retrieved, indices = retrieve_chunks(question, index, chunks, embeddings)
    context = "\n\n".join(retrieved)

    prompt = f"""You are StudyMate, an academic assistant designed to help students.
Answer the student's question using ONLY the context provided from their study materials.
If the answer is not in the context, say so clearly. Do not make up information.

Context:
{context}

Question: {question}
Answer:"""

    answer = query_ollama(prompt, stream=False)
    return answer.strip(), retrieved, indices