# ADR-0002: Modular Core and Skills

- **Status:** Accepted
- **Date:** 2026-12-12
- **Decision makers:** Lucy project maintainers

## Context

Lucy needs to support different capabilities without turning its core into a collection of tightly coupled features.

As the project grows, new capabilities such as water tracking, task management, reminders, document processing, and external integrations should be added without modifying the assistant's orchestration logic every time.

The architecture must also support a hands-on workshop where participants can understand the system and implement a new capability independently.

## Decision

Lucy will use a modular architecture composed of:

1. **Core:** Responsible for request handling, skill discovery, orchestration, policy validation, and response generation.
2. **Skills:** Independent modules that implement specific capabilities through a shared contract.
3. **Interfaces:** Components that allow users to interact with Lucy, independently of the core implementation.
4. **Memory:** Responsible for local persistence and retrieval of user-approved information.
5. **Integrations:** Optional adapters for external services and providers.

The core must not contain business logic belonging to individual skills.

Skills must communicate with the core through explicit interfaces and structured inputs and outputs. A skill must not directly depend on another skill's internal implementation.

## Alternatives Considered

### Monolithic implementation

Rejected because every new capability would increase coupling and make testing and maintenance harder.

### Microservices architecture

Rejected for the initial version because separate services introduce deployment, networking, and operational complexity that is unnecessary for a local personal assistant.

### Plugin system based on unrestricted dynamic imports

Deferred. Dynamic loading may be explored later, but the initial implementation will use an explicit and controlled skill registry.

## Consequences

### Positive

- New capabilities can be developed independently.
- The core remains small and easier to test.
- Skills can be enabled or disabled without changing orchestration logic.
- Workshop participants can build their own skills.
- The architecture supports future extensions.

### Trade-offs

- A shared skill contract must be defined and maintained.
- The core needs a registry to discover available skills.
- More modules and interfaces introduce some initial structural overhead.

## Implementation Notes

- Define a common skill interface using Python protocols or abstract base classes.
- Implement an explicit skill registry.
- Keep skills independent from the user interface.
- Validate inputs and outputs at the core boundary.
- Avoid introducing microservices or distributed infrastructure in the initial implementation.

## References

- Project README
- ADR-0001: Local-First Architecture
