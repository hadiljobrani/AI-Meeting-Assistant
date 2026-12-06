from pydantic import BaseModel
class Task(BaseModel):
    """Une tâche détectée dans la réunion."""
    task: str
    responsible: str
    deadline: str
class Analysis(BaseModel):
    """Le formulaire que le LLM doit remplir (tous les champs sont obligatoires)."""
    summary: str
    participants: list[str]
    decisions: list[str]
    tasks: list[Task]
class MeetingOut(BaseModel):
    """Ce que l'API renvoie pour une réunion complète."""
    id: int
    title: str
    date: str
    language: str
    transcript: str
    summary: str
    participants: list[str]
    decisions: list[str]
    tasks: list[Task]
class MeetingListItem(BaseModel):
    """Ce que l'API renvoie pour la liste « Réunions récentes »."""
    id: int
    title: str
    date: str
    nb_decisions: int
    nb_tasks: int