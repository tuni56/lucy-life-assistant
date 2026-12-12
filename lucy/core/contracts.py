
from dataclasses import dataclass, field
from typing import Any, Protocol


@dataclass(frozen=True)
class SkillRequest:
    """Structured input received by a skill."""

    user_id: str
    skill_name: str
    action: str
    parameters: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class SkillResponse:
    """Structured output returned by a skill."""

    success: bool
    message: str
    data: dict[str, Any] = field(default_factory=dict)


class Skill(Protocol):
    """Contract that every Lucy skill must implement."""

    @property
    def name(self) -> str:
        """Unique skill identifier."""
        ...

    @property
    def description(self) -> str:
        """Human-readable skill description."""
        ...

    def execute(self, request: SkillRequest) -> SkillResponse:
        """Execute a validated skill request."""
        ...
