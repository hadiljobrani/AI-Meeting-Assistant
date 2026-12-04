from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app import database
from app.config import FRONTEND_URL
from app.routers import meetings
@asynccontextmanager
async def lifespan(app):
    database.init_db()  # crée la table au démarrage si elle n'existe pas
    yield
app = FastAPI(title="AI Meeting Assistant API", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(meetings.router)
@app.get("/health")
def health():
    return {"status": "ok"}