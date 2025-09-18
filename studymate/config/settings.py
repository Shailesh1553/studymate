# Configuration settings for StudyMate

# Embedding Model
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# Ollama Model (must be pulled with `ollama pull mistral`)
OLLAMA_MODEL = "mistral"

# Ollama API Endpoint
OLLAMA_API_URL = "http://localhost:11434/api/generate"

# Chunking Parameters
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# Retrieval
TOP_K = 3