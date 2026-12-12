
import pytest

from lucy.core.contracts import SkillRequest, SkillResponse
from lucy.core.registry import SkillRegistry


class DummySkill:
    name = "dummy"
    description = "A test skill."

    def execute(self, request: SkillRequest) -> SkillResponse:
        return SkillResponse(
            success=True,
            message="Executed successfully.",
        )


def test_register_and_retrieve_skill():
    registry = SkillRegistry()
    skill = DummySkill()

    registry.register(skill)

    assert registry.get("dummy") is skill


def test_register_duplicate_skill_raises_error():
    registry = SkillRegistry()

    registry.register(DummySkill())

    with pytest.raises(ValueError, match="already registered"):
        registry.register(DummySkill())


def test_get_unknown_skill_raises_error():
    registry = SkillRegistry()

    with pytest.raises(KeyError, match="not registered"):
        registry.get("unknown")


def test_list_skills_returns_sorted_names():
    registry = SkillRegistry()

    class AnotherSkill(DummySkill):
        name = "another"

    registry.register(DummySkill())
    registry.register(AnotherSkill())

    assert registry.list_skills() == ["another", "dummy"]
