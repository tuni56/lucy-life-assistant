
import pytest

from lucy.core.contracts import SkillRequest
from lucy.memory.database import Database
from lucy.memory.water_repository import WaterRepository
from lucy.skills.water_tracker import WaterTrackerSkill


@pytest.fixture
def skill(tmp_path):
    database = Database(tmp_path / "test_lucy.db")
    database.initialize()
    repository = WaterRepository(database)
    return WaterTrackerSkill(repository)


def test_log_water(skill):
    request = SkillRequest(
        user_id="user-1",
        skill_name="water_tracker",
        action="log",
        parameters={"amount_ml": 250},
    )

    response = skill.execute(request)

    assert response.success is True
    assert response.data["amount_ml"] == 250
    assert response.message == "Recorded 250 ml of water."


def test_daily_summary(skill):
    skill.execute(
        SkillRequest(
            user_id="user-1",
            skill_name="water_tracker",
            action="log",
            parameters={"amount_ml": 250},
        )
    )

    response = skill.execute(
        SkillRequest(
            user_id="user-1",
            skill_name="water_tracker",
            action="summary",
        )
    )

    assert response.success is True
    assert response.data["total_ml"] == 250


@pytest.mark.parametrize("amount", [0, -100, "250", True, None])
def test_log_water_rejects_invalid_amount(skill, amount):
    request = SkillRequest(
        user_id="user-1",
        skill_name="water_tracker",
        action="log",
        parameters={"amount_ml": amount},
    )

    response = skill.execute(request)

    assert response.success is False


def test_unknown_action_is_rejected(skill):
    request = SkillRequest(
        user_id="user-1",
        skill_name="water_tracker",
        action="delete",
    )

    response = skill.execute(request)

    assert response.success is False
    assert "Unsupported action" in response.message
