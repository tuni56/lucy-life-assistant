
from lucy.app import create_assistant
from lucy.core.contracts import SkillRequest


def test_complete_water_tracking_flow(tmp_path):
    assistant = create_assistant(tmp_path / "lucy_test.db")

    log_request = SkillRequest(
        user_id="user-1",
        skill_name="water_tracker",
        action="log",
        parameters={"amount_ml": 350},
    )

    log_response = assistant.handle(log_request)

    assert log_response.success is True
    assert log_response.data["amount_ml"] == 350

    summary_request = SkillRequest(
        user_id="user-1",
        skill_name="water_tracker",
        action="summary",
    )

    summary_response = assistant.handle(summary_request)

    assert summary_response.success is True
    assert summary_response.data["total_ml"] == 350
