
from lucy.core.contracts import Skill


class SkillRegistry:
    """Stores and provides access to registered Lucy skills."""

    def __init__(self) -> None:
        self._skills: dict[str, Skill] = {}

    def register(self, skill: Skill) -> None:
        """Register a skill using its unique name."""
        if skill.name in self._skills:
            raise ValueError(f"Skill '{skill.name}' is already registered.")

        self._skills[skill.name] = skill

    def get(self, name: str) -> Skill:
        """Retrieve a registered skill by name."""
        try:
            return self._skills[name]
        except KeyError:
            raise KeyError(f"Skill '{name}' is not registered.") from None

    def list_skills(self) -> list[str]:
        """Return the names of all registered skills."""
        return sorted(self._skills.keys())
