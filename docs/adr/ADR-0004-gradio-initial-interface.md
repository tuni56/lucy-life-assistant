# ADR-0004: Gradio as Initial Interface

- **Status:** Proposed
- **Date:** 2026-12-12
- **Decision makers:** Lucy project maintainers

## Context

Lucy needs an accessible interface for users to interact with the assistant during development and throughout the PyCon tutorial.

The initial interface should require minimal frontend development, integrate naturally with Python, and allow participants to focus on assistant architecture rather than web application infrastructure.

The interface must remain replaceable without requiring changes to the core or individual skills.

## Decision

Gradio will be used as the initial graphical interface.

It will provide a simple local web interface for submitting text requests and displaying structured responses.

Gradio will be an optional project dependency. The core application must remain executable and testable without Gradio installed.

The interface will communicate with the core through explicit application interfaces rather than accessing skills, repositories, or database internals directly.

## Alternatives Considered

### Streamlit

Considered because of its simplicity and Python integration. Gradio was selected for its straightforward interaction model and suitability for assistant-style inputs and outputs.

### FastAPI with a custom frontend

Deferred because it introduces additional backend and frontend development work that is not necessary for the initial workshop.

### Terminal-only interface

Considered as a useful fallback for testing and environments where a graphical interface is unavailable. It will not be the primary demonstration interface.

## Consequences

### Positive

- Fast development of a functional interface.
- Minimal frontend knowledge required.
- Natural integration with Python components.
- Suitable for a local workshop environment.
- Interface can evolve independently from the core.

### Trade-offs

- Less control over visual design than a custom frontend.
- Gradio introduces an additional optional dependency.
- Advanced interaction patterns may eventually require a different interface.

## Implementation Notes

- Keep Gradio inside the interfaces package.
- Do not import Gradio from the core.
- Bind interface events to application-level methods.
- Provide a terminal-based execution path for testing and troubleshooting.
- Bind the interface to localhost by default.

## References

- Project README
- ADR-0001: Local-First Architecture
- ADR-0002: Modular Core and Skills
