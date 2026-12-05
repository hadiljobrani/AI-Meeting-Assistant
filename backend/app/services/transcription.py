import av
from faster_whisper import WhisperModel

from app.config import WHISPER_MODEL

# Compatibilité av 19 : on retire l'option metadata_errors que faster-whisper envoie
_orig_open = av.open


def _open_compat(*args, **kwargs):
    kwargs.pop("metadata_errors", None)
    return _orig_open(*args, **kwargs)


av.open = _open_compat

_model = None


def get_model():
    """Charge Whisper une seule fois (le chargement est lent)."""
    global _model
    if _model is None:
        _model = WhisperModel(WHISPER_MODEL, device="cpu", compute_type="int8")
    return _model


def transcribe(audio_path, language="fr"):
    segments, _ = get_model().transcribe(
        audio_path, language=language, vad_filter=True
    )
    parts = [
        {"start": round(s.start, 1), "end": round(s.end, 1), "text": s.text.strip()}
        for s in segments
    ]
    return {"text": " ".join(p["text"] for p in parts), "segments": parts}