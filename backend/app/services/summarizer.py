import ollama

from app.config import OLLAMA_MODEL
from app.schemas import Analysis

SYSTEM_PROMPT = """Tu rédiges des comptes rendus de réunion, en français.
Tu reçois la transcription d'une réunion et tu remplis TOUS les champs du JSON :
- summary : 3 à 5 phrases reformulées. Ne recopie JAMAIS la transcription.
- participants : les personnes citées dans la transcription.
- decisions : une phrase par décision prise.
- tasks : une entrée par action à faire, avec task, responsible et deadline.
Règles :
- Lis la transcription phrase par phrase et n'oublie aucune décision ni tâche.
- "Nous avons décidé de..." est une décision.
- "X doit..." est une tâche, jamais une décision.
- N'invente rien : utilise uniquement ce qui est dit dans la transcription.
- Si un responsable ou une échéance n'est pas mentionné, écris "Non précisé".
- S'il n'y a aucune décision ou aucune tâche, renvoie une liste vide [].
- L'exemple montre seulement le format : ne recopie pas son contenu.
Exemple de format :
{"summary": "L'équipe a fait deux choix et réparti le travail.",
 "participants": ["Sara", "Ali"],
 "decisions": ["Utiliser l'outil X", "Publier le projet en mai"],
 "tasks": [
  {"task": "Tester l'outil", "responsible": "Ali", "deadline": "vendredi"},
  {"task": "Rédiger le guide", "responsible": "Sara", "deadline": "Non précisé"}
 ]}"""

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
    raw = response.message.content
    print("REPONSE OLLAMA :", raw)  # debug : à retirer plus tard
    analysis = Analysis.model_validate_json(raw)
    for task in analysis.tasks:
        task.responsible = task.responsible.strip() or "Non précisé"
        task.deadline = task.deadline.strip() or "Non précisé"
    return analysis