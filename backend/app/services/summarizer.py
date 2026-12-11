import ollama

from app.config import OLLAMA_MODEL
from app.schemas import Analysis

LANGUAGES = {"fr": "français", "en": "anglais", "ar": "arabe"}

SYSTEM_PROMPT = """Tu rédiges des comptes rendus de réunion.
Tu reçois la transcription d'une réunion et tu remplis TOUS les champs du JSON :
- summary : 3 à 5 phrases reformulées. Ne recopie JAMAIS la transcription.
- participants : les personnes citées dans la transcription.
- decisions : une phrase par décision prise.
- tasks : une entrée par action à faire, avec task, responsible et deadline.
Règles :
- Lis la transcription phrase par phrase et n'oublie aucune décision ni tâche.
- "Nous avons décidé", "we decided", "قررنا" annoncent une décision.
- "X doit", "X must / will / needs to", "يجب على" annoncent une tâche, jamais une décision.
- N'invente rien : utilise uniquement ce qui est dit dans la transcription.
- Si un responsable ou une échéance n'est pas mentionné, écris "Non précisé".
- S'il n'y a aucune décision ou aucune tâche, renvoie une liste vide [].
- L'exemple montre seulement le format : ne recopie ni son contenu ni sa langue.
Exemple de format :
{"summary": "L'équipe a fait deux choix et réparti le travail.",
 "participants": ["Sara", "Ali"],
 "decisions": ["Utiliser l'outil X", "Publier le projet en mai"],
 "tasks": [
  {"task": "Tester l'outil", "responsible": "Ali", "deadline": "vendredi"},
  {"task": "Rédiger le guide", "responsible": "Sara", "deadline": "Non précisé"}
 ]}"""


def analyze(transcript, language="fr"):
    name = LANGUAGES.get(language, "français")
    system = f"{SYSTEM_PROMPT}\nÉcris summary, decisions, task et deadline en {name}."

    response = ollama.chat(
        model=OLLAMA_MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": f"Transcription :\n{transcript}"},
        ],
        format=Analysis.model_json_schema(),
        options={"temperature": 0, "num_ctx": 4096, "num_predict": 1000},
    )
    raw = response.message.content
    print("REPONSE OLLAMA :", raw, flush=True)  # debug : à retirer plus tard
    analysis = Analysis.model_validate_json(raw)
    for task in analysis.tasks:
        task.responsible = task.responsible.strip() or "Non précisé"
        task.deadline = task.deadline.strip() or "Non précisé"
    return analysis