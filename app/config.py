import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = "llama-3.1-8b-instant"
EMBED_MODEL = "all-MiniLM-L6-v2"
CHUNK_SIZE = 300
TOP_K = 3