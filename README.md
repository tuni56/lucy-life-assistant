# Lucy — Your Open-Source Life Assistant

**Technology that adapts to your life.**

Lucy is an open-source, modular personal assistant built with Python.
It aims to help people simplify everyday tasks through natural interaction,
useful capabilities, and technology they can understand and extend.

Lucy follows a local-first approach: essential features run on the user's
machine, personal data stays local by default, and external services are
optional integrations.

## Vision

Build a personal assistant that adapts to people's needs instead of forcing
people to adapt to technology.

## Core Principles

- **Local-first:** essential capabilities work locally.
- **Privacy by design:** personal information stays under the user's control.
- **Modular:** capabilities are implemented as independent skills.
- **Multimodal:** text is the starting point; voice and document interaction
  are planned extensions.
- **Extensible:** developers can create and register their own skills.
- **Human-controlled:** sensitive actions require explicit user confirmation.

## Initial Capabilities

| Capability | Initial scope |
|---|---|
| Text interaction | Core interface |
| Water tracking | First local skill |
| Personal information | Future skill |
| Document assistant | Future capability |
| Voice interaction | Planned extension |
| External services | Optional integrations |

## Architecture

Lucy separates the interaction layer from the assistant core, skills,
local persistence, and optional integrations.

The core is responsible for interpreting requests, applying policies,
selecting skills, and coordinating execution.

Skills implement specific capabilities and communicate with the core
through a shared contract.

See `docs/architecture/` for architecture documentation and diagrams.

## Technology Stack

- Python 3.12
- uv
- SQLite
- Gradio (initial interface)
- pytest
- Ruff

## Project Structure

```text
lucy/
├── docs/
│   ├── adr/
│   ├── architecture/
│   ├── setup/
│   ├── troubleshooting/
│   └── workshop/
├── examples/
├── lucy/
│   ├── core/
│   ├── interfaces/
│   ├── skills/
│   ├── memory/
│   └── integrations/
├── scripts/
├── tests/
├── pyproject.toml
├── README.md
└── CONTRIBUTING.md
