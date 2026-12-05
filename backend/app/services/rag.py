import chromadb
import ollama
from app import database
from app.config import BASE_DIR, OLLAMA_MODEL
EMBED_MODEL = "bge-m3"
client = chromadb.PersistentClient(path=str(BASE_DIR / "data" / "chroma"))
collection = client.get_or_create_collection("meetings", metadata={"hnsw:space": "cosine"})
def embed(texts):
    return ollama.embed(model=EMBED_MODEL, input=texts)["embeddings"]
def build_chunks(meeting):
    tasks = "; ".join(
        f"{t['task']} (responsable : {t['responsible']}, echeance : {t['deadline']})"
        for t in meeting["tasks"]
    )
    report = (
        f"Resume : {meeting['summary']}\n"
        f"Decisions : {'; '.join(meeting['decisions'])}\n"
        f"Taches : {tasks}"
    )
    chunks = [(report, "compte rendu")]
    segments = meeting["segments"]
    for i in range(0, len(segments), 5):
        group = segments[i:i + 5]
        text = " ".join(s["text"] for s in group)
        start = int(group[0]["start"])
        chunks.append((text, f"{start // 60:02d}:{start % 60:02d}"))
    return chunks
def sync_index():
    for meeting in database.list_meetings():
        if collection.get(where={"meeting_id": meeting["id"]})["ids"]:
            continue
        chunks = build_chunks(meeting)
        texts = [f"Reunion {meeting['title']} du {meeting['date']} : {c[0]}" for c in chunks]
        collection.add(
            ids=[f"{meeting['id']}-{i}" for i in range(len(chunks))],
            documents=texts,
            embeddings=embed(texts),
            metadatas=[
                {"meeting_id": meeting["id"], "title": meeting["title"], "moment": c[1]}
                for c in chunks
            ],
        )
def answer(question):
    sync_index()
    if collection.count() == 0:
        return {"answer": "Aucune reunion enregistree.", "sources": []}
    found = collection.query(
        query_embeddings=embed([question]), n_results=min(4, collection.count())
    )
    context = "\n\n".join(found["documents"][0])
    response = ollama.chat(
        model=OLLAMA_MODEL,
        messages=[
            {"role": "system", "content": "Reponds en francais uniquement avec le contexte. "
             "Si l'information est absente, dis que tu ne sais pas."},
            {"role": "user", "content": f"Contexte :\n{context}\n\nQuestion : {question}"},
        ],
        options={"temperature": 0, "num_ctx": 8192},
    )
    sources = [f"{m['title']} ({m['moment']})" for m in found["metadatas"][0]]
    return {"answer": response["message"]["content"], "sources": sources}