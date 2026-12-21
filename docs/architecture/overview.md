# Architecture overview

> Status: planned. Nothing here is implemented yet. This page describes
> the architecture that Phases 1–14 will build.

## Shape: a modular monolith

The platform starts as one deployable FastAPI application with clearly
separated modules, plus Celery workers that run the same code base. See
[ADR 0002](decisions/0002-modular-monolith.md).

```text
document-verification/
├── apps/
│   ├── api/                  # FastAPI application (Phase 1)
│   └── web/                  # Next.js dashboard (Phase 11)
├── backend/
│   ├── modules/
│   │   ├── identity/         # Users, organizations, roles, API keys
│   │   ├── documents/        # Upload and document lifecycle
│   │   ├── storage/          # Local and S3-compatible storage adapters
│   │   ├── metadata/         # PDF and image metadata
│   │   ├── ocr/              # Text extraction
│   │   ├── forensics/        # Image and PDF anomaly checks
│   │   ├── signatures/       # Digital signature validation
│   │   ├── classification/   # Document type classification
│   │   ├── business/         # Business identity checks
│   │   ├── comparison/       # Cross-document consistency
│   │   ├── review/           # Human review, decisions and challenges
│   │   ├── risk/             # Findings and risk aggregation
│   │   ├── reporting/        # Reports and exports
│   │   └── audit/            # Security and activity events
│   ├── common/               # Shared types, errors and utilities
│   └── config/               # Settings and feature flags
├── workers/                  # Celery entrypoints
├── integrations/             # External provider adapters
├── migrations/               # Alembic
├── tests/                    # unit / integration / security / fixtures
└── docs/
```

Module rules:

- A module exposes a small service interface. Other modules call that
  interface, never its database tables directly.
- Every tenant-owned record carries `owner_scope`, and every query
  filters by it. Authorization is enforced in the service layer, not
  only in the API or the UI.
- Each check (detector) is independent and versioned, and returns
  `Finding` records. It never returns a bare score.

## Processing flow

```text
Client ──► FastAPI
             ├─ authenticate and authorize
             ├─ validate upload, enforce quotas, scan for malware
             ├─ store original (private, random key)
             └─ create Document and VerificationJob ──► return job reference
                                     │
                                     ▼
                              Celery queue (Redis)
                                     │
                                     ▼
                       Sandboxed processing worker
                 ┌──────────────┬──────────────┬──────────────┐
                 ▼              ▼              ▼
             Metadata          OCR         Forensics / Signatures
                 └──────────────┴──────┬───────┘
                                       ▼
                                Classification
                                       ▼
                       Business checks (authorized providers)
                                       ▼
                      Cross-document checks (document sets)
                                       ▼
                             Findings aggregation
                                       ▼
                    Report ──► API / dashboard / signed webhook
                                       ▼
                         Human review (decisions, challenges)
```

Heavy analysis never runs inside the upload request (see
[ADR 0004](decisions/0004-background-jobs.md)).

## Findings model

Every check produces findings with these fields:

| Field | Meaning |
| --- | --- |
| `check_id`, `check_version` | Which detector ran, and which version of it |
| `result` | `pass`, `warning`, `fail`, `unavailable` or `not_applicable` |
| `severity` | How much the finding matters, if confirmed |
| `confidence` | Only where it is meaningful |
| `evidence` | The observed signal, such as a region, a metadata field or an object reference |
| `explanation`, `limitations` | Plain-language meaning, and what the check cannot establish |
| `recommended_action` | What a reviewer should do next |
| source and time | Required for external checks |

An aggregate score, if one is offered, is labelled as a triage aid. It is
never a probability of fraud and never a decision.

## Core entities

User, Organization, Membership, ApiCredential, Document, DocumentPage,
ExtractedField, VerificationJob (which targets a document or a document
set), Finding, ReviewDecision, Report, DocumentSet, DocumentSetItem,
ExternalCheck, WebhookSubscription, RetentionPolicy, AuditEvent.

The full field list is in the project plan. It will be turned into
Alembic migrations in Phase 1.

## Related documents

- [Threat model](../security/threat-model.md)
- [Supported formats and limits](../supported-formats.md)
- [Architecture decision records](decisions/)
