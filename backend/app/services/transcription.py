from faster_whisper import WhisperModel
from app.config import WHISPER_MODEL
# Mots que Whisper doit savoir écrire (nom du projet, prénoms)
VOCABULARY = "MemoAI, Nour, Hadil"
_model = None
def get_model():
    """Charge Whisper une seule fois (le chargement est lent)."""
    global _model
    if _model is None:
        _model = WhisperModel(WHISPER_MODEL, device="cpu", compute_type="int8")
    return _model
def transcribe(audio_path, language="fr"):
    segments, _ = get_model().transcribe(
        audio_path,
        language=language,
        vad_filter=True,
        initial_prompt=VOCABULARY,
    )
    parts = [
        {"start": round(s.start, 1), "end": round(s.end, 1), "text": s.text.strip()}
        for s in segments
    ]
    return {"text": " ".join(p["text"] for p in parts), "segments": parts}