import redis.asyncio as redis
from ..core.config import settings

redis_client = redis.from_url(
    f"redis://default:SVJGFsiS0svLsJSi8eOB9TZRWaDKgFKu@redis-17602.crce275.eu-west3-1.gcp.cloud.redislabs.com:17602",
    encoding="utf-8",
    decode_responses=True
)

async def get_redis_client() -> redis.Redis:
    return redis_client