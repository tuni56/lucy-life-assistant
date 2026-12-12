
from lucy.core.policy import PolicyDecision, PolicyEngine


def test_authorized_action_is_allowed():
    policy = PolicyEngine()

    result = policy.authorize("water_tracker", "log")

    assert result.decision == PolicyDecision.ALLOW


def test_unknown_action_is_denied():
    policy = PolicyEngine()

    result = policy.authorize("water_tracker", "delete_all")

    assert result.decision == PolicyDecision.DENY


def test_unknown_skill_is_denied():
    policy = PolicyEngine()

    result = policy.authorize("unknown_skill", "execute")

    assert result.decision == PolicyDecision.DENY
