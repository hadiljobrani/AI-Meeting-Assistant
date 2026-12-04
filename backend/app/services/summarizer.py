import ollama

from app.config import OLLAMA_MODEL
from app.schemas import Analysis

SYSTEM_PROMPT = """Tu es un assistant qui rédige des comptes rendus de réunion.
Analyse la transcription et remplis : résumé, participants, décisions, tâches
(chaque tâche avec son responsable et son échéance).
Règles :
- N'invente rien : utilise uniquement ce qui est dit dans la transcription.
- Si un responsable ou une échéance n'est pas mentionné, écris "Non précisé".
- Réponds en français, dans un style professionnel."""


def analyze(transcript):
    response = ollama.chat(
        model=OLLAMA_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Transcription :\n{transcript}"},
        ],
        format=Analysis.model_json_schema(),
        options={"temperature": 0, "num_ctx": 8192},
    )
    return Analysis.model_validate_json(response.message.content)