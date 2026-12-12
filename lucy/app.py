
from pathlib import Path

from lucy.core.assistant import Assistant
from lucy.core.policy import PolicyEngine
from lucy.core.registry import SkillRegistry
from lucy.memory.database import Database
from lucy.memory.water_repository import WaterRepository
from lucy.skills.water_tracker import WaterTrackerSkill


def create_assistant(db_path: str | Path = "data/lucy.db") -> Assistant:
    """Initialize Lucy and register its available skills."""

    database = Database(db_path)
    database.initialize()

    water_repository = WaterRepository(database)
    water_skill = WaterTrackerSkill(water_repository)

    registry = SkillRegistry()
    registry.register(water_skill)

    policy = PolicyEngine()

    return Assistant(
        registry=registry,
        policy=policy,
    )
