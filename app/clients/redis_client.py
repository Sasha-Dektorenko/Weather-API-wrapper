import redis.asyncio as redis
from ..core.config import settings

if settings.redis_url:
    redis_client = redis.from_url(
        settings.redis_url,
        encoding="utf-8",
        decode_responses=True
    )
else:
    redis_client = redis.Redis(
        host=settings.redis_host,
        port=settings.redis_port,
        encoding="utf-8",
        decode_responses=True
    )

async def get_redis_client() -> redis.Redis:
    return redis_client