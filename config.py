import os
from dotenv import load_dotenv

load_dotenv(override=True)

API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

print("Loaded key length:", len(API_KEY))

if not API_KEY:
    raise ValueError("API key missing")