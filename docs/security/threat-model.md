# Threat model

> Version 0.1 (Phase 0). Review it at the end of every phase, and
> whenever a new external integration or input format is added.

## Assets

| Asset | Why it matters |
| --- | --- |
| Uploaded documents | Identity, financial, employment, health and business-confidential data |
| Derived data (OCR text, extracted fields, page renderings, reports) | Contains the same personal data as the originals |
| Findings and review decisions | Can affect people's access to services, jobs or contracts |
| API keys, sessions, webhook secrets | Grant access to all of the above |
| Provider credentials (registry APIs) | Paid, rate-limited and subject to legal terms |
| Audit log | Evidence of who did what; must not be altered |
| Detector logic and thresholds | Public by design, so they can be studied by attackers |

## Actors

- **Anonymous internet user**, on public instances.
- **Authenticated user or API client** of one tenant.
- **Malicious tenant**, trying to reach another tenant's data.
- **Forger**, trying to get a manipulated document through the checks.
- **Compromised dependency or supply chain**.
- **Insider or operator** with infrastructure access.
- **External provider**: a registry or data provider returning
  unexpected or hostile data.

## Trust boundaries

1. Client ↔ API (the internet).
2. API ↔ worker (job queue). **Uploaded file bytes are untrusted on both
   sides.**
3. Worker ↔ file parsers (PDF, image, OCR). This is the highest-risk
   code.
4. Application ↔ PostgreSQL / Redis / object storage.
5. Application ↔ external providers and webhook receivers.

## Threats and planned mitigations

| # | Threat | Mitigation | Phase |
| --- | --- | --- | --- |
| T1 | A crafted PDF or image causes code execution or a crash in a parser | Malware scan before parsing; parsers run only in workers; sandbox with no network access, non-root user, read-only filesystem, and CPU, memory and time limits; dependency scanning; fuzzing of malformed-file fixtures | 2, 13 |
| T2 | Decompression bomb (huge pixel counts, deeply compressed streams) | Pillow `MAX_IMAGE_PIXELS`; limits on PDF stream size and page count; per-job timeouts | 2 |
| T3 | Extension, MIME or file-signature mismatch disguising a file type | Check all three, then confirm the file actually parses; reject on any mismatch | 2 |
| T4 | Cross-tenant access to documents, findings or reports | `owner_scope` on every tenant table from the first migration; authorization in the service layer; cross-tenant tests in CI | 1 |
| T5 | Two tenants share or link a document because of identical content hashes | Duplicate detection only within a tenant; uniqueness constraints include `owner_scope` | 2 |
| T6 | Guessable or exposed document URLs | Random storage keys; no public URLs; downloads only through an authorized, audited endpoint | 2 |
| T7 | Path traversal through filenames | Never use client filenames as storage paths; store them as metadata only | 2 |
| T8 | Stolen or leaked API keys | Store only hashes of keys; scope and revoke keys; record last use; rate limits | 1 |
| T9 | **Detector probing:** a forger resubmits a forgery and adjusts it until it passes | Rate limits per key and tenant; coarser detector output on public instances; monitoring for repeated similar submissions; documentation stating that passing is not proof of authenticity | 2, 12 |
| T10 | Findings misread as verdicts, leading to unfair decisions | The findings model (evidence plus limitations), no bare fraud score, human review and challenge workflow, careful wording in the UI and API | 3, 11 |
| T11 | A registry lookup is reported as successful when it failed or was not authorized | `ExternalCheck` records provider, status, time and response; anything not completed is reported as `unavailable`; no scraping or bypassing of access controls | 9 |
| T12 | Personal data leaks through logs, error messages or audit events | Structured logging with redaction; no document contents in logs; audit events refer to resources by ID | 1 |
| T13 | Deleted data survives in derived artifacts or backups | Deletion cascades to pages, fields, renderings and reports; backups expire on a schedule that matches the retention policy | 2, 13 |
| T14 | Server-side request forgery through webhook URLs | Validate URLs (block private and link-local ranges); send webhooks from an isolated client; sign payloads | 12 |
| T15 | Supply-chain compromise | Pinned dependencies; Dependabot and `pip-audit`; container image scanning; minimal base images | 0, 13 |
| T16 | Abuse of compute resources (OCR-heavy uploads) | Quotas, upload size and page limits, rate limits, job timeouts | 2 |

## Out of scope (for now)

- Defending against a fully compromised host or operator. Operators are
  trusted to run their own infrastructure.
- Guaranteeing that forgeries are detected. Detectors are signals and
  will miss some manipulations.

## Open questions

- How much detector detail should public instances return by default?
  (T9) This needs a decision before Phase 12.
- Should the parser sandbox use gVisor or seccomp profiles, or only
  container limits? This needs a decision in Phase 13.
