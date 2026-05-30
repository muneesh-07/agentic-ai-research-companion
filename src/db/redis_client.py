import redis.asyncio as aioredis
import os
from dotenv import load_dotenv
 
load_dotenv()
 
_redis_client = None
 
 
async def get_redis() -> aioredis.Redis:
    """
    Returns a shared async Redis client.
    Call get_redis() anywhere you need Redis access.
    """
    global _redis_client
    if _redis_client is None:
        _redis_client = aioredis.Redis(
            host=os.getenv("REDIS_HOST", "localhost"),
            port=int(os.getenv("REDIS_PORT", 6379)),
            decode_responses=True,   # returns str, not bytes
        )
        # verify connection
        await _redis_client.ping()
        print("[Redis] Connection established.")
    return _redis_client
 
 
async def close_redis():
    global _redis_client
    if _redis_client:
        await _redis_client.aclose()
        _redis_client = None
        print("[Redis] Connection closed.")