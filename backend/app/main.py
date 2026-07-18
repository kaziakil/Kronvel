from contextlib import asynccontextmanager
from typing import AsyncIterator

import redis.asyncio as aioredis
from fastapi import FastAPI

from app.api.routes import health
from app.core.config import get_settings
from app.core.logging import configure_logging
from app.repositories.postgres_repository import init_pool

settings = get_settings()
configure_logging(settings.log_level)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    redis_client = None
    pg_pool = None

    try:
        redis_client = aioredis.from_url(settings.redis_url)
        pg_pool = await init_pool(settings.database_url)

        app.state.redis_client = redis_client
        app.state.pg_pool = pg_pool

        yield

    finally:
        if redis_client is not None:
            await redis_client.aclose()

        if pg_pool is not None:
            await pg_pool.close()


app = FastAPI(
    title="Kronvel Backend",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(health.router)


@app.get("/")
async def root() -> dict[str, str]:
    return {
        "service": "kronvel-backend",
        "status": "ok",
    }

