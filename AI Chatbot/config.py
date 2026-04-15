import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

MODEL_NAME = "llama-3.1-8b-instant"
SYSTEM_PROMPT = "You are a helpful AI assistant."

TEMPERATURE = 0.7