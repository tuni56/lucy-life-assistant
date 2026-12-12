import pytest

from lucy.core.assistant import Assistant
from lucy.core.contracts import SkillRequest, SkillResponse
from lucy.core.policy import PolicyEngine
from lucy.core.registry import SkillRegistry


class DummySkill:
    name = "water_tracker"
    description = "A test water tracking skill."

    def execute(self, request: SkillRequest) -> SkillResponse:
        return SkillResponse(
            success=True,
            message="Water logged.",
            data={"amount_ml": request.parameters["amount_ml"]},
        )


@pytest.fixture
def assistant():
    registry = SkillRegistry()
    registry.register(DummySkill())

    return Assistant(
        registry=registry,
        policy=PolicyEngine(),
    )


def test_assistant_executes_authorized_action(assistant):
    request = SkillRequest(
        user_id="test-user",
        skill_name="water_tracker",
        action="log",
        parameters={"amount_ml": 250},
    )

    response = assistant.handle(request)

    assert response.success is True
    assert response.message == "Water logged."
    assert response.data["amount_ml"] == 250


def test_assistant_rejects_unauthorized_action(assistant):
    request = SkillRequest(
        user_id="test-user",
        skill_name="water_tracker",
        action="delete_all",
    )

    response = assistant.handle(request)

    assert response.success is False
    assert response.data["decision"] == "deny"


def test_assistant_handles_unknown_skill(assistant):
    request = SkillRequest(
        user_id="test-user",
        skill_name="unknown",
        action="execute",
    )

    response = assistant.handle(request)

    assert response.success is False
    assert "not registered" in response.message
