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


### 5.2 Génération du compte rendu

Après la transcription audio réalisée avec Whisper, notre application utilise un modèle de langage (LLM) via **Ollama** pour transformer le texte obtenu en un compte rendu de réunion structuré.

#### 1. Technologies et modèles utilisés

- **Modèle de langage (LLM) :** Llama 3.2:1b.
- **Outil d'exécution du modèle :** Ollama, permet d'exécuter le modèle de langage localement et de communiquer avec lui.
- **Bibliothèque Python :** Pydantic, utilisée pour valider et structurer les données.
- **Langage de programmation :** Python, utilisé pour développer la fonctionnalité de génération du compte rendu.

#### 2. Fonctionnement du modèle Llama dans notre application

À partir de la transcription reçue, le modèle Llama effectue plusieurs opérations internes pour analyser le texte et générer le compte rendu.

**1. Tokenisation (Tokenization)**

Le tokenizer de Llama découpe le texte de la transcription et les instructions en unités appelées tokens.

**2. Transformation en représentations vectorielles (Embeddings)**

Les tokens sont transformés en représentations numériques permettant au modèle de traiter le texte et de comprendre les relations entre les différents éléments du contexte.

**3. Analyse de la transcription**

Le modèle reçoit deux messages transmis par notre application à travers `ollama.chat()` :

- **System prompt :** contient les instructions et les règles à respecter.
- **User prompt :** contient la transcription de la réunion à analyser.

**4. Génération du compte rendu**

En tenant compte de la transcription et des instructions, Llama génère progressivement les informations demandées : résumé, participants, décisions et tâches.

#### 3. Méthode utilisée : Prompt Engineering

Nous avons défini un prompt système (`SYSTEM_PROMPT`) contenant des instructions précises pour guider le modèle dans la génération du compte rendu.

Le modèle doit extraire les informations suivantes :

- **Résumé :** synthèse de la réunion en 3 à 5 phrases reformulées.
- **Participants :** personnes citées dans la transcription.
- **Décisions :** décisions réellement prises pendant la réunion.
- **Tâches :** actions à réaliser, avec leur responsable et leur échéance.

Des règles sont également définies pour éviter les informations inventées. Lorsqu'un responsable ou une échéance n'est pas mentionné, la valeur « Non précisé » est utilisée.

#### 4. Génération et validation du résultat

La réponse du modèle est générée au format JSON en respectant le schéma défini par `Analysis.model_json_schema()`.

Ce schéma, défini avec Pydantic dans `schemas.py`, contient les champs suivants :

- `summary` : chaîne de caractères.
- `participants` : liste de chaînes de caractères.
- `decisions` : liste de chaînes de caractères.
- `tasks` : liste d'objets contenant `task`, `responsible` et `deadline`.

La réponse est ensuite validée avec `Analysis.model_validate_json()` afin de vérifier sa conformité avec la structure attendue.

Enfin, les champs responsables et échéances sont nettoyés. Les valeurs vides sont remplacées par « Non précisé ».

#### 5. Paramètres de génération

Les paramètres utilisés dans l'appel à Ollama sont :

| Paramètre | Valeur | Fonction |
|---|---|---|
| Temperature | 0 | Réduit la variabilité de la génération |
| num_ctx | 4096 | Définit la taille du contexte disponible |
| num_predict | 1000 | Limite le nombre de tokens générés |

#### 6. Gestion des langues

L'application prend en charge trois langues pour la génération du compte rendu : français, anglais et arabe.

#### 7. Limites

La qualité du compte rendu dépend de la qualité de la transcription fournie au modèle. Des erreurs de transcription peuvent entraîner des erreurs dans le résumé ou l'extraction des décisions et des tâches.

Le modèle peut également omettre ou mal interpréter certaines informations malgré les instructions du prompt. La validation Pydantic garantit la structure des données, mais ne garantit pas l'exactitude de leur contenu.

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
