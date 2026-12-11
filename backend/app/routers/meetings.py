import shutil
import uuid
from pathlib import Path

from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from fastapi.responses import Response

from app import database
from app.config import AUDIO_DIR, MAX_AUDIO_MB
from app.schemas import MeetingListItem, MeetingOut
from app.services.pdf_report import build_pdf
from app.services.summarizer import analyze
from app.services.transcription import transcribe

router = APIRouter(prefix="/meetings", tags=["Réunions"])

ALLOWED_EXTENSIONS = {".mp3", ".wav", ".m4a", ".webm"}


@router.post("", response_model=MeetingOut)
def create_meeting(
    title: str = Form(...),
    date: str = Form(...),
    language: str = Form("fr"),
    file: UploadFile = File(...),
):
    # 1. Vérifier puis sauvegarder l'audio
    ext = Path(file.filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(400, "Format non accepté (MP3, WAV, M4A, WEBM)")
    audio_path = AUDIO_DIR / f"{uuid.uuid4().hex}{ext}"
    with open(audio_path, "wb") as out:
        shutil.copyfileobj(file.file, out)
    if audio_path.stat().st_size > MAX_AUDIO_MB * 1024 * 1024:
        audio_path.unlink()
        raise HTTPException(413, f"Fichier trop lourd (limite {MAX_AUDIO_MB} Mo)")

    # 2. Audio -> texte (Whisper)
    transcription = transcribe(str(audio_path), language)
    if not transcription["text"].strip():
        raise HTTPException(422, "Aucune parole détectée dans cet audio")

    # 3. Texte -> compte rendu (Ollama)
    try:
         analysis = analyze(transcription["text"], language)
    except ConnectionError:
        raise HTTPException(503, "Ollama ne répond pas : lance l'application Ollama")
    except ValueError:
        raise HTTPException(502, "Ollama a renvoyé une réponse inexploitable")

    # 4. Sauvegarde (SQLite)
    meeting_id = database.save_meeting(
        {
            "title": title,
            "date": date,
            "language": language,
            "audio_path": str(audio_path),
            "transcript": transcription["text"],
            "segments": transcription["segments"],
            "summary": analysis.summary,
            "participants": analysis.participants,
            "decisions": analysis.decisions,
            "tasks": [t.model_dump() for t in analysis.tasks],
        }
    )
    return database.get_meeting(meeting_id)


@router.get("", response_model=list[MeetingListItem])
def list_meetings():
    return [
        {
            "id": m["id"],
            "title": m["title"],
            "date": m["date"],
            "nb_decisions": len(m["decisions"]),
            "nb_tasks": len(m["tasks"]),
        }
        for m in database.list_meetings()
    ]


@router.get("/{meeting_id}", response_model=MeetingOut)
def get_meeting(meeting_id: int):
    meeting = database.get_meeting(meeting_id)
    if meeting is None:
        raise HTTPException(404, "Réunion introuvable")
    return meeting


@router.get("/{meeting_id}/pdf")
def meeting_pdf(meeting_id: int):
    meeting = database.get_meeting(meeting_id)
    if meeting is None:
        raise HTTPException(404, "Réunion introuvable")
    return Response(
        content=build_pdf(meeting),
        media_type="application/pdf",
        headers={
            "Content-Disposition": f'attachment; filename="compte-rendu-{meeting_id}.pdf"'
        },
    )