import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
AUDIO_DIR = BASE_DIR / "storage" / "audio"
DB_PATH = BASE_DIR / "data" / "meetings.db"

WHISPER_MODEL = os.getenv("WHISPER_MODEL", "small")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1:8b")
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")

MAX_AUDIO_MB = 25

AUDIO_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH.parent.mkdir(parents=True, exist_ok=True)