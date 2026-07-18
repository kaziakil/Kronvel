from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import asyncpg

from app.core.exceptions import RepositoryError
from shared.schemas.anomaly import Anomaly, AnomalySeverity, AnomalyType
from shared.schemas.node import NodeHealthStatus, NodeState


class PostgresNodeRepository:
    """Durable node state. Implements the Repository interface (see base.py)."""

    def __init__(self, pool: asyncpg.Pool):
        self._pool = pool

    async def get(self, key: str) -> NodeState | None:
        row = await self._pool.fetchrow(
            "SELECT node, gpu_count, health_status, updated_at FROM nodes WHERE node = $1",
            key,
        )
        if row is None:
            return None

        return NodeState(
            node=row["node"],
            gpu_count=row["gpu_count"],
            health_status=NodeHealthStatus(row["health_status"]),
            gpus=[],  # Per-GPU detail lives in hot state (Redis).
            updated_at=row["updated_at"],
        )

    async def save(self, key: str, item: NodeState) -> None:
        try:
            await self._pool.execute(
                """
                INSERT INTO nodes (node, gpu_count, health_status, updated_at)
                VALUES ($1, $2, $3, $4)
                ON CONFLICT (node) DO UPDATE
                SET gpu_count = EXCLUDED.gpu_count,
                    health_status = EXCLUDED.health_status,
                    updated_at = EXCLUDED.updated_at
                """,
                key,
                item.gpu_count,
                item.health_status.value,
                item.updated_at,
            )
        except asyncpg.PostgresError as exc:
            raise RepositoryError(f"Failed to save node '{key}': {exc}") from exc

    async def list(self, **filters: Any) -> list[NodeState]:
        rows = await self._pool.fetch(
            "SELECT node, gpu_count, health_status, updated_at FROM nodes"
        )

        return [
            NodeState(
                node=row["node"],
                gpu_count=row["gpu_count"],
                health_status=NodeHealthStatus(row["health_status"]),
                gpus=[],
                updated_at=row["updated_at"],
            )
            for row in rows
        ]

    async def delete(self, key: str) -> None:
        await self._pool.execute(
            "DELETE FROM nodes WHERE node = $1",
            key,
        )


class PostgresAnomalyRepository:
    """Durable anomaly history. Implements the Repository interface (see base.py)."""

    def __init__(self, pool: asyncpg.Pool):
        self._pool = pool

    async def get(self, key: str) -> Anomaly | None:
        row = await self._pool.fetchrow(
            "SELECT * FROM anomalies WHERE id = $1",
            int(key),
        )
        return self._row_to_model(row) if row else None

    async def save(self, key: str, item: Anomaly) -> None:
        # key is unused for inserts (id is SERIAL); present to satisfy the Repository interface.
        try:
            await self._pool.execute(
                """
                INSERT INTO anomalies (
                    node,
                    gpu_index,
                    anomaly_type,
                    severity,
                    metric_value,
                    threshold,
                    description,
                    detected_at
                )
                VALUES ($1, $2, $3, $4, $5, $6, $7, $8)
                """,
                item.node,
                item.gpu_index,
                item.anomaly_type.value,
                item.severity.value,
                item.metric_value,
                item.threshold,
                item.description,
                item.detected_at,
            )
        except asyncpg.PostgresError as exc:
            raise RepositoryError(
                f"Failed to save anomaly for node '{item.node}': {exc}"
            ) from exc

    async def list(self, **filters: Any) -> list[Anomaly]:
        node = filters.get("node")

        if node:
            rows = await self._pool.fetch(
                """
                SELECT *
                FROM anomalies
                WHERE node = $1
                ORDER BY detected_at DESC
                LIMIT 100
                """,
                node,
            )
        else:
            rows = await self._pool.fetch(
                """
                SELECT *
                FROM anomalies
                ORDER BY detected_at DESC
                LIMIT 100
                """
            )

        return [self._row_to_model(row) for row in rows]

    async def delete(self, key: str) -> None:
        await self._pool.execute(
            "DELETE FROM anomalies WHERE id = $1",
            int(key),
        )

    @staticmethod
    def _row_to_model(row: asyncpg.Record) -> Anomaly:
        return Anomaly(
            node=row["node"],
            gpu_index=row["gpu_index"],
            anomaly_type=AnomalyType(row["anomaly_type"]),
            severity=AnomalySeverity(row["severity"]),
            metric_value=row["metric_value"],
            threshold=row["threshold"],
            description=row["description"],
            detected_at=row["detected_at"],
        )


async def init_pool(dsn: str) -> asyncpg.Pool:
    pool = await asyncpg.create_pool(dsn=dsn, min_size=1, max_size=10)

    schema_path = Path(__file__).with_name("schema.sql")

    async with pool.acquire() as conn:
        await conn.execute(schema_path.read_text(encoding="utf-8"))

    return pool

