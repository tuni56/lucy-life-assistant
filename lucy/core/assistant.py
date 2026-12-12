
from lucy.core.contracts import SkillRequest, SkillResponse
from lucy.core.policy import PolicyDecision, PolicyEngine
from lucy.core.registry import SkillRegistry


class Assistant:
    """Orchestrates requests, authorization, and skill execution."""

    def __init__(
        self,
        registry: SkillRegistry,
        policy: PolicyEngine,
    ) -> None:
        self.registry = registry
        self.policy = policy

    def handle(self, request: SkillRequest) -> SkillResponse:
        """Process a request through the registered skill and policy."""

        try:
            skill = self.registry.get(request.skill_name)
        except KeyError as error:
            return SkillResponse(
                success=False,
                message=str(error),
            )

        policy_result = self.policy.authorize(
            skill_name=skill.name,
            action=request.action,
        )

        if policy_result.decision != PolicyDecision.ALLOW:
            return SkillResponse(
                success=False,
                message=policy_result.reason,
                data={"decision": policy_result.decision.value},
            )

        return skill.execute(request)
