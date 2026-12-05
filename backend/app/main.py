from contextlib import asynccontextmanager

import ollama
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app import database
from app.config import FRONTEND_URL
from app.routers import ask, meetings


@asynccontextmanager
async def lifespan(app):
    database.init_db()
    yield


app = FastAPI(title="AI Meeting Assistant API", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_URL],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(meetings.router)
app.include_router(ask.router)


@app.exception_handler(ollama.ResponseError)
def ollama_error(request, exc):
    return JSONResponse(status_code=502, content={"detail": f"Erreur Ollama : {exc.error}"})


@app.get("/health")
def health():
    return {"status": "ok"}