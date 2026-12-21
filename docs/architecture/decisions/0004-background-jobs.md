# 0004. Run analysis in Celery workers from Phase 2

- **Status:** Accepted
- **Date:** 2026-12-21

## Context

OCR and forensic analysis can take seconds to minutes per document, and
they parse untrusted files. Running them inside the upload request would
block API workers, make request timeouts likely, and put the parsers in
the same process as authentication and the database credentials.

## Decision

- Use **Celery with Redis** as the job system.
- Add a minimal worker in **Phase 2**, together with ingestion, so no
  analysis is ever written to run synchronously.
- Uploads return a `VerificationJob` reference. Clients poll for the
  result, or (from Phase 12) receive a signed webhook.
- Jobs are idempotent: they are keyed on the job ID and an optional
  client `Idempotency-Key`, and record attempts and failures.
- Retries with backoff, dead-letter handling and monitoring come in
  Phase 12. Sandboxing (no network access, non-root user, resource
  limits) is designed in from the start and enforced in Phase 13.

## Consequences

- Redis is a required service, including in local development.
- Tests need a mode that runs tasks immediately, plus at least one
  integration test against a real worker.

## Alternatives considered

- **Dramatiq / RQ:** simpler, but Celery has more operational tooling and
  more people already know it.
- **FastAPI background tasks:** run inside the API process, so they give
  no isolation and do not survive a restart.
