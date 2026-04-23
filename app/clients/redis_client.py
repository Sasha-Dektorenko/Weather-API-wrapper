import redis
from ..core.config import settings

redis_client = redis.from_url(
    f"redis://{settings.redis_host}:{settings.redis_port}/0",
    encoding="utf-8",
    decode_responses=True
)

async def get_redis_client() -> redis.Redis:
    return redis_client