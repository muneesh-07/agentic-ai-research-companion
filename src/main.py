from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api.routes import router
from src.db.connection import get_pool, close_pool
from src.db.redis_client import get_redis, close_redis


@asynccontextmanager
async def lifespan(app: FastAPI):

    # ---------- STARTUP ----------
    await get_pool()
    await get_redis()

    print("[Startup] PostgreSQL connected.")
    print("[Startup] Redis connected.")

    yield

    # ---------- SHUTDOWN ----------
    await close_pool()
    await close_redis()

    print("[Shutdown] Resources closed.")


app = FastAPI(
    title="Agentic AI Research Companion",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "agentic-ai-research-companion",
        "version": "1.0.0",
    }