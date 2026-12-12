# ADR-0001: Local-First Architecture

- **Status:** Accepted
- **Date:** 2026-12-12
- **Decision makers:** Lucy project maintainers

## Context

Lucy is designed to be a personal assistant that users can run on their own computers.

The project must remain accessible to people with different levels of technical experience, hardware capabilities, and internet connectivity.

Depending on cloud services, remote APIs, or paid AI providers for essential functionality would introduce operational costs, external dependencies, privacy concerns, and potential service availability issues.

For a workshop environment such as PyCon, reliable execution must not depend on continuous internet access or external service availability.

## Decision

Lucy will follow a local-first architecture.

Its essential functionality must run on the user's machine without requiring:

- Cloud infrastructure.
- Paid API subscriptions.
- Remote language models.
- Continuous internet connectivity.
- External databases.

Local components will handle core orchestration, skill execution, and data persistence.

External services and AI providers may be added as optional integrations, but they must never be mandatory for the assistant's basic operation.

## Alternatives Considered

### Cloud-first architecture

Rejected because it introduces infrastructure costs, network dependencies, and additional privacy considerations.

### API-dependent architecture

Rejected because essential functionality would depend on third-party availability, credentials, rate limits, and pricing.

### Hybrid architecture as the default

Deferred. A hybrid model may be useful for advanced integrations, but the initial implementation must establish a fully functional local baseline first.

## Consequences

### Positive

- Users retain control over their data.
- Core functionality works offline after installation.
- No mandatory cloud or API costs.
- Easier workshop execution in environments with limited connectivity.
- Lower dependency on external providers.

### Trade-offs

- Local hardware limits available processing capacity.
- Some advanced capabilities may be unavailable without optional integrations.
- Users may need to install additional local dependencies for extended functionality.

## Implementation Notes

- Use SQLite for initial local persistence.
- Keep external integrations behind explicit interfaces.
- Do not send user data to external services without explicit authorization.
- Provide a functional text-based workflow without requiring an LLM.

## References

- Project README
- ADR-0002: Modular Core and Skills
