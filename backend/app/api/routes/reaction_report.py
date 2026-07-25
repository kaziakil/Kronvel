from fastapi import APIRouter, Request

from app.services.reaction_report_service import ReactionReportService

router = APIRouter(
    prefix="/reaction-report",
    tags=["reaction-report"],
)


@router.get("")
async def get_reaction_report(
    request: Request,
) -> dict:
    service: ReactionReportService = request.app.state.reaction_report_service
    return await service.get_report()
