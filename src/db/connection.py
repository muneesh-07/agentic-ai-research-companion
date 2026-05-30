import asyncpg
import os
from dotenv import load_dotenv
 
load_dotenv()
 
_pool = None  # module-level pool, shared across the app
 
 
async def get_pool() -> asyncpg.Pool:
    """
    Returns the existing connection pool, or creates one if not yet initialized.
    Call this once at app startup via lifespan.
    """
    global _pool
    if _pool is None:
        _pool = await asyncpg.create_pool(
            host=os.getenv("POSTGRES_HOST", "localhost"),
            port=int(os.getenv("POSTGRES_PORT", 5432)),
            user=os.getenv("POSTGRES_USER", "admin"),
            password=os.getenv("POSTGRES_PASSWORD", "Agent123"),
            database=os.getenv("POSTGRES_DB", "research_db"),
            min_size=2,       # minimum connections kept alive
            max_size=10,      # max concurrent connections
            command_timeout=60,
        )
        print("[DB] PostgreSQL connection pool created.")
    return _pool
 
 
async def close_pool():
    """Call this at app shutdown to gracefully close all connections."""
    global _pool
    if _pool:
        await _pool.close()
        _pool = None
        print("[DB] PostgreSQL connection pool closed.")