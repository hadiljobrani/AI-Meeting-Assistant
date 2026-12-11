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


## 5. Partie Intelligence Artificielle

Cette partie présente les techniques d'intelligence artificielle réellement utilisées dans le projet.

### 5.1 Transcription automatique

## Configuration de Faster-Whisper

Pour la transcription audio, notre application utilise **Faster-Whisper**, une bibliothèque Python qui permet d'exécuter le modèle Whisper de manière optimisée grâce à CTranslate2.

### Modèle et paramètres utilisés

- **Bibliothèque :** Faster-Whisper
- **Version :** 1.2.1
- **Modèle pré-entraîné :** Whisper Small
- **Langue de transcription :** Français (`fr`) par défaut
- **Device :** CPU
- **Type de calcul :** INT8 (`compute_type="int8"`)
- **Filtrage des silences :** Activé (`vad_filter=True`)
- **Initial Prompt :** `MemoAI, Nour, Hadil`, utilisé pour aider le modèle à reconnaître certains noms et mots spécifiques.

Le modèle est chargé une seule fois au premier appel afin d'éviter de le recharger à chaque transcription.

### Environnement matériel et logiciel

- **Système d'exploitation :** Windows
- **Processeur :** 13th Gen Intel(R) Core(TM) i5-13420H
- **Mémoire RAM :** 8 Go
- **Version de Python :** 3.13.17
- **Version de Faster-Whisper :** 1.2.1

### Méthode d'utilisation du modèle

Nous utilisons un modèle Whisper Small déjà pré-entraîné. Aucun entraînement supplémentaire du modèle n'a été réalisé dans notre projet.

La transcription fonctionne par **inférence** : l'application transmet le fichier audio au modèle, qui retourne le texte reconnu ainsi que les segments de transcription avec leurs temps de début et de fin.

Le paramètre `INT8` permet de réduire l'utilisation de la mémoire et d'adapter l'exécution du modèle à notre environnement CPU.




### 5.3 Système RAG (Retrieval-Augmented Generation)

Notre application intègre un système RAG qui permet à l'utilisateur de poser des questions sur les réunions enregistrées et d'obtenir des réponses basées sur leur contenu.

Le système fonctionne en cinq étapes :

**1. Découpage des documents (Chunking)**

Les données de chaque réunion sont divisées en plusieurs morceaux (chunks). Un premier morceau contient le résumé, les décisions et les tâches de la réunion. Les segments de transcription sont ensuite regroupés par groupes de cinq afin de créer des morceaux supplémentaires.

**2. Transformation en vecteurs (Embeddings)**

Chaque morceau de texte est transformé en vecteur numérique à l'aide du modèle d'embedding **BGE-M3**, exécuté avec la bibliothèque Ollama. Cette représentation permet de rechercher des informations selon leur sens et non uniquement selon les mots utilisés.

**3. Stockage vectoriel**

Les morceaux de texte, leurs vecteurs et leurs métadonnées sont stockés dans **ChromaDB**, dans une collection appelée `meetings`. Le stockage est persistant afin de conserver les données entre les exécutions de l'application. La similarité cosinus est utilisée pour comparer les vecteurs.

**4. Recherche des informations pertinentes (Retrieval)**

Lorsqu'un utilisateur pose une question, celle-ci est transformée en vecteur avec BGE-M3. Le système recherche ensuite dans ChromaDB les quatre morceaux les plus pertinents au maximum par rapport à la question.

**5. Génération de la réponse (Generation)**

Les morceaux retrouvés sont transmis au modèle de langage **Llama 3.2:1b**, exécuté localement avec Ollama, accompagnés de la question de l'utilisateur.

Le modèle génère une réponse en français en se basant sur le contexte fourni. Si l'information recherchée est absente du contexte, le modèle est invité à indiquer qu'il ne connaît pas la réponse.

**Technologies et modèles utilisés :**

- **Bibliothèque de recherche vectorielle :** ChromaDB.
- **Bibliothèque d'exécution des modèles :** Ollama.
- **Modèle d'embedding :** BGE-M3.
- **Modèle de génération :** Llama 3.2:1b.
- **Mesure de similarité :** Cosinus.

Le système retourne également les sources des informations utilisées dans la réponse, notamment le titre de la réunion et le moment correspondant.