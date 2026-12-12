
from dataclasses import dataclass
from enum import StrEnum


class PolicyDecision(StrEnum):
    ALLOW = "allow"
    REQUIRE_CONFIRMATION = "require_confirmation"
    DENY = "deny"


@dataclass(frozen=True)
class PolicyResult:
    decision: PolicyDecision
    reason: str


class PolicyEngine:
    """Centralized authorization rules for Lucy skills."""

    def __init__(self) -> None:
        self._rules: dict[tuple[str, str], PolicyDecision] = {
            ("water_tracker", "log"): PolicyDecision.ALLOW,
            ("water_tracker", "summary"): PolicyDecision.ALLOW,
        }

    def authorize(
        self,
        skill_name: str,
        action: str,
        confirmed: bool = False,
    ) -> PolicyResult:
        """Evaluate whether a skill action is allowed to execute."""

        decision = self._rules.get(
            (skill_name, action),
            PolicyDecision.DENY,
        )

        if decision == PolicyDecision.DENY:
            return PolicyResult(
                decision=decision,
                reason=f"Action '{action}' is not permitted for skill '{skill_name}'.",
            )

        if decision == PolicyDecision.REQUIRE_CONFIRMATION and not confirmed:
            return PolicyResult(
                decision=decision,
                reason="This action requires explicit user confirmation.",
            )

        return PolicyResult(
            decision=PolicyDecision.ALLOW,
            reason="Action authorized.",
        )
