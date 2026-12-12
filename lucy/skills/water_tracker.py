
from datetime import UTC, datetime

from lucy.core.contracts import SkillRequest, SkillResponse
from lucy.memory.water_repository import WaterRepository


class WaterTrackerSkill:
    """Tracks a user's daily water consumption."""

    name = "water_tracker"
    description = "Records water consumption and provides daily summaries."

    def __init__(self, repository: WaterRepository) -> None:
        self.repository = repository

    def execute(self, request: SkillRequest) -> SkillResponse:
        if request.action == "log":
            return self._log_water(request)

        if request.action == "summary":
            return self._daily_summary(request)

        return SkillResponse(
            success=False,
            message=f"Unsupported action: {request.action}",
        )

    def _log_water(self, request: SkillRequest) -> SkillResponse:
        amount_ml = request.parameters.get("amount_ml")

        if not isinstance(amount_ml, int) or isinstance(amount_ml, bool):
            return SkillResponse(
                success=False,
                message="Water amount must be an integer in milliliters.",
            )

        if amount_ml <= 0:
            return SkillResponse(
                success=False,
                message="Water amount must be greater than zero.",
            )

        record = self.repository.log_water(
            user_id=request.user_id,
            amount_ml=amount_ml,
        )

        return SkillResponse(
            success=True,
            message=f"Recorded {amount_ml} ml of water.",
            data=record,
        )

    def _daily_summary(self, request: SkillRequest) -> SkillResponse:
        today = datetime.now(UTC).date().isoformat()

        total = self.repository.get_daily_total(
            user_id=request.user_id,
            date=today,
        )

        return SkillResponse(
            success=True,
            message=f"You have consumed {total} ml of water today.",
            data={
                "user_id": request.user_id,
                "date": today,
                "total_ml": total,
            },
        )
