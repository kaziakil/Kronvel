from app.repositories.postgres_repository import (
    PostgresActionAuditRepository,
)


class ReactionReportService:
    def __init__(
        self,
        audit_repo: PostgresActionAuditRepository,
    ):
        self._audit_repo = audit_repo

    async def get_report(self) -> dict:
        history = await self._audit_repo.list()

        successful = sum(
            1
            for audit in history
            if audit.executed
        )

        avoided_minutes = successful * 20

        gpu_capacity_saved = successful * 20

        return {
            "successful_remediations": successful,
            "avoided_downtime_minutes": avoided_minutes,
            "gpu_capacity_saved": gpu_capacity_saved,
        }
    