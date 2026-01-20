# Configuration file for RAG Interview Coach

# OpenAI API settings
OPENAI_API_KEY = "your-api-key-here"
OPENAI_MODEL = "gpt-3.5-turbo"

# Vector store settings
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
VECTOR_DB_PATH = "models/vector_store"

# Data settings
DATA_DIR = "data"
SUPPORTED_FILE_TYPES = [".txt", ".pdf", ".docx", ".md"]

# Retrieval settings
TOP_K_RESULTS = 5
CONTEXT_WINDOW = 3

# Generation settings
MAX_TOKENS = 500
TEMPERATURE = 0.7

# Interview settings
DEFAULT_DIFFICULTY = "medium"
SESSION_TIMEOUT_MINUTES = 60