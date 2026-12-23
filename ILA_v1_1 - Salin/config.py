import os
from pathlib import Path
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")
AI_PROVIDER = os.getenv("AI_PROVIDER", "demo").strip().lower()
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://127.0.0.1:11434").rstrip("/")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "")
DB_PATH = Path(os.getenv("ILA_DB_PATH", str(ROOT / "database" / "ila_v11.db")))
DEMO_SCOPE = os.getenv("ILA_DEMO_SCOPE", "session").strip().lower()
