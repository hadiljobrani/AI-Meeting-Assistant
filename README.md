# 🎙️ AI Meeting Assistant

Application web qui transforme l'enregistrement audio d'une réunion en compte rendu structuré (résumé, participants, décisions, tâches), avec un assistant RAG pour poser des questions sur les réunions passées.

---

**👥 Groupe de projet**

- Hadil Jobrani
- Nour El Houda Jemni

---

## 1. Description du projet

### 🎯 Objectif

L'objectif de notre application est de faciliter la gestion des réunions en automatisant la création des comptes rendus et en permettant de retrouver facilement les informations importantes grâce à un assistant RAG.

### ❓ Problématique

La rédaction des comptes rendus de réunion prend beaucoup de temps. Il est aussi possible d'oublier certaines informations importantes, comme les décisions prises ou les tâches attribuées aux participants.

Notre projet cherche donc à répondre à la question suivante :

**Comment faciliter la rédaction des comptes rendus de réunion et permettre de retrouver facilement les informations importantes à partir d'un simple enregistrement audio ?**

---

## 2. Travail réalisé

### Fonctionnalités développées

- Import d'un fichier audio (MP3, WAV, M4A, WEBM, 25 Mo max) avec titre, date et langue.
- Transcription automatique de l'audio avec horodatage (Whisper).
- Génération d'un compte rendu structuré : résumé, participants, décisions, tâches (responsable + échéance, « Non précisé » si absent).
- Sauvegarde et historique des réunions (SQLite).
- Affichage des résultats par onglets : Résumé, Décisions, Tâches, Transcription.
- Liste des réunions récentes, ouverture d'une réunion au clic.
- Assistant RAG : questions sur le contenu des réunions, réponse avec sources (réunion + minute).
- Gestion des erreurs (format refusé, fichier trop lourd, aucune parole détectée, Ollama éteint).

### Tâches effectuées (par réunion de travail)

| Réunion | Contenu |
| ------- | --------------------------------------------------------- |
| 1 | Conception, choix du sujet, architecture |
| 2 | Front-end React (interface statique, composants) |
| 3 | Back-end FastAPI : transcription, résumé, base de données |
| 4 | Connexion front/back, assistant RAG (ChromaDB), tests |

---

## 3. Technologies et bibliothèques

**Front-end :** React, Vite, lucide-react (icônes), CSS.

**Back-end :** Python, FastAPI, Uvicorn, Pydantic, python-multipart, python-dotenv.

**IA (en local) :**

- faster-whisper (modèle `small`) : transcription audio
- Ollama (`llama3.2:1b`) : génération du compte rendu et des réponses
- Ollama `bge-m3` : embeddings
- ChromaDB : base vectorielle pour le RAG


**Données :** SQLite (`meetings.db`).

**Outils :** Git / GitHub, VS Code, Git Bash.
