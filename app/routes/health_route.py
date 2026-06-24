from fastapi import APIRouter, Depends
from ..clients.redis_client import get_redis_client
import redis.asyncio as redis
from loguru import logger

health_router = APIRouter(tags=["Health"])

@health_router.get("/health", summary="System Health Check", description="Checks if the API is running and Redis is connected.")
async def health_check(redis_client: redis.Redis = Depends(get_redis_client)):
    try:
        await redis_client.ping()
        redis_status = "ok"
    except Exception as e:
        logger.error(f"Redis health check failed: {e}")
        redis_status = "failed"

    return {
        "status": "ok" if redis_status == "ok" else "degraded",
        "redis": redis_status
    }
