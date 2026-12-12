# ADR-0003: SQLite for Local Persistence

- **Status:** Accepted
- **Date:** 2026-12-12
- **Decision makers:** Lucy project maintainers

## Context

Lucy needs persistent local storage for information explicitly provided or approved by the user.

The initial implementation requires a lightweight database that supports structured data, transactions, and reliable persistence without introducing additional infrastructure.

The database must be easy to install, operate, back up, and use in a workshop environment.

## Decision

Lucy will use SQLite as its default persistence layer.

The database will be stored locally on the user's machine. Application components will access it through a dedicated persistence layer rather than executing database queries throughout the core or individual skills.

The initial implementation will use Python's standard-library `sqlite3` module.

## Alternatives Considered

### PostgreSQL

Rejected for the initial version because it requires a separate database service and additional operational setup.

### JSON files

Rejected as the primary persistence mechanism because concurrent access, relational queries, and transactional updates become harder to manage as the application grows.

### Cloud databases

Rejected because they conflict with the local-first architecture and introduce external dependencies.

## Consequences

### Positive

- No additional database server is required.
- SQLite is included in Python's standard library.
- Transactions provide reliable data updates.
- The database can be inspected and backed up using standard tools.
- Workshop setup remains relatively simple.

### Trade-offs

- SQLite is designed primarily for local application workloads.
- Concurrent writes require careful handling.
- Database migrations must be managed as the schema evolves.
- The database file requires appropriate local protection and backup practices.

## Implementation Notes

- Encapsulate database access behind repository interfaces.
- Keep database initialization separate from application startup logic.
- Use parameterized SQL queries.
- Define an explicit schema and migration strategy.
- Store database files in a local data directory excluded from version control.
- Persist only information necessary for the functionality requested by the user.

## References

- Project README
- ADR-0001: Local-First Architecture
- ADR-0002: Modular Core and Skills
