import json
from src.db.redis_client import get_redis
 
JOB_TTL_SECONDS = 3600  # jobs expire from Redis after 1 hour
 
 
async def set_job_status(job_id: str, status: str, extra: dict = None):
    """
    Store job status in Redis.
    status: "pending" | "running" | "done" | "failed"
    extra: optional dict with additional data (e.g. quality_score, iteration)
    """
    redis = await get_redis()
    payload = {"status": status}
    if extra:
        payload.update(extra)
    await redis.setex(
        f"job:{job_id}:status",
        JOB_TTL_SECONDS,
        json.dumps(payload),
    )
 
 
async def get_job_status(job_id: str) -> dict | None:
    """
    Retrieve job status from Redis.
    Returns None if the job_id doesn't exist (expired or never created).
    """
    redis = await get_redis()
    raw = await redis.get(f"job:{job_id}:status")
    if raw is None:
        return None
    return json.loads(raw)
 
 
# =============================================================
# FILE 4: src/db/session_repo.py
# PostgreSQL repository for sessions and research runs
# =============================================================
 
from src.db.connection import get_pool
import json
from datetime import datetime, timezone
from uuid import UUID
 
 
class SessionRepository:
 
    async def create_session(self, session_id: str, topic: str) -> dict:
        """Insert a new session row and return it."""
        pool = await get_pool()
        async with pool.acquire() as conn:
            row = await conn.fetchrow(
                """
                INSERT INTO sessions (session_id, topic, status, created_at)
                VALUES ($1, $2, 'pending', $3)
                RETURNING *
                """,
                session_id,
                topic,
                datetime.now(timezone.utc),
            )
        return dict(row)
 
    async def get_session(self, session_id: str) -> dict | None:
        """Fetch a session by ID. Returns None if not found."""
        pool = await get_pool()
        async with pool.acquire() as conn:
            row = await conn.fetchrow(
                "SELECT * FROM sessions WHERE session_id = $1",
                session_id,
            )
        return dict(row) if row else None
 
    async def update_session_status(self, session_id: str, status: str):
        pool = await get_pool()
        async with pool.acquire() as conn:
            await conn.execute(
                "UPDATE sessions SET status = $1 WHERE session_id = $2",
                status,
                session_id,
            )
 
    async def save_run(
        self,
        session_id: str,
        iteration: int,
        research_output: str,
        critique: str,
        gaps: list[str],
        quality_score: float,
    ) -> dict:
        """Persist a single research iteration to the DB."""
        pool = await get_pool()
        async with pool.acquire() as conn:
            row = await conn.fetchrow(
                """
                INSERT INTO research_runs
                    (session_id, iteration, research_output, critique,
                     gaps, quality_score, created_at)
                VALUES ($1, $2, $3, $4, $5, $6, $7)
                RETURNING *
                """,
                session_id,
                iteration,
                research_output,
                critique,
                json.dumps(gaps),
                quality_score,
                datetime.now(timezone.utc),
            )
        return dict(row)
 
    async def get_latest_run(self, session_id: str) -> dict | None:
        pool = await get_pool()
        async with pool.acquire() as conn:
            row = await conn.fetchrow(
                """
                SELECT * FROM research_runs
                WHERE session_id = $1
                ORDER BY iteration DESC
                LIMIT 1
                """,
                session_id,
            )
        return dict(row) if row else None
 
 
# Singleton — import this everywhere
session_repo = SessionRepository()
 
 