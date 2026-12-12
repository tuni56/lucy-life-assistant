# ADR-0005: Policy and Authorization Before Execution

- **Status:** Accepted
- **Date:** 2026-12-12
- **Decision makers:** Lucy project maintainers

## Context

Lucy is designed to execute capabilities on behalf of its users through independent skills and optional integrations.

Some operations are read-only, while others may modify or delete information, access sensitive data, or interact with external services.

Allowing skills to execute actions without a centralized authorization mechanism would create security, privacy, and user-control risks.

The architecture must ensure that user intent is validated before an operation is executed.

## Decision

Lucy will implement a centralized policy and authorization layer before executing skills.

Every requested action must pass through this layer before execution.

The policy layer will:

1. Validate whether the requested capability is available.
2. Check whether the action is permitted.
3. Classify the operation according to its potential impact.
4. Require explicit user confirmation for actions designated as requiring approval.
5. Reject unauthorized or invalid requests.
6. Record relevant execution outcomes without unnecessarily storing sensitive information.

Skills must not bypass this mechanism or independently grant themselves additional permissions.

An optional language model may help interpret user intent, but it cannot authorize or execute operations.

## Alternatives Considered

### Skills manage their own authorization

Rejected because security rules would become duplicated and inconsistent across modules.

### Allow all actions by default

Rejected because it provides insufficient protection against unintended operations.

### Require confirmation for every action

Rejected because it would create unnecessary friction for harmless operations, such as reading locally stored information.

## Consequences

### Positive

- Authorization rules are centralized.
- User control is enforced consistently.
- Skills cannot independently bypass policy.
- Sensitive operations can require explicit approval.
- The design supports future integrations with external services.

### Trade-offs

- The policy layer introduces additional orchestration logic.
- Each skill must declare its required capabilities and operation characteristics.
- Confirmation flows require a clear interface between the core and user-facing interfaces.

## Implementation Notes

- Define explicit action categories and permission requirements.
- Distinguish read-only operations from operations with side effects.
- Require confirmation before executing designated sensitive or external actions.
- Never treat an LLM response as an authorization decision.
- Keep authorization independent from the graphical interface.
- Test permitted, denied, and confirmation-required scenarios.

## References

- Project README
- ADR-0001: Local-First Architecture
- ADR-0002: Modular Core and Skills
