from typing import AsyncIterator

import asyncpg
import redis.asyncio as aioredis
from fastapi import Request

from app.repositories.postgres_repository import PostgresAnomalyRepository, PostgresNodeRepository


def get_redis_client(request: Request) -> aioredis.Redis:
    return request.app.state.redis_client


def get_pg_pool(request: Request) -> asyncpg.Pool:
    return request.app.state.pg_pool


def get_node_repository(request: Request) -> PostgresNodeRepository:
    return PostgresNodeRepository(request.app.state.pg_pool)


def get_anomaly_repository(request: Request) -> PostgresAnomalyRepository:
    return PostgresAnomalyRepository(request.app.state.pg_pool)

