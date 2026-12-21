# 0002. Start as a modular monolith

- **Status:** Accepted
- **Date:** 2026-12-21

## Context

The project needs to be easy for contributors to run, and cheap for
individuals and small businesses to self-host. Some parts (OCR and
forensics) are heavy and will need to scale separately later.

## Decision

Build one FastAPI application with clearly separated modules under
`backend/modules/`. Heavy work runs in Celery workers built from the
same code base. A module is split into its own service only when
measured load or isolation needs justify it.

## Consequences

- Local development is one `docker compose up`, with no service mesh.
- Module boundaries must be enforced by review (modules call each
  other's service interfaces, never each other's tables), or the code
  will become tangled.
- Workers can still be sandboxed and scaled on their own, because they
  are separate processes.

## Alternatives considered

- **Microservices from the start:** far too much operational overhead
  for the project's size and contributor base.
