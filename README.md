# Document Verification Platform

An open-source, self-hostable document verification platform for
individuals and organizations. It combines document metadata extraction,
OCR, forensic anomaly detection, digital signature inspection, business
identity checks and explainable cross-document analysis through an API
and web interface.

> **Status: Phase 0 (project foundation).** There is no runnable
> application yet. This repository currently holds the project's
> licence, contribution rules, architecture decisions and threat model.
> The FastAPI service arrives in Phase 1. See [Roadmap](#roadmap).

## What this project is, and is not

The platform reports **signals and evidence**, not verdicts.

- A suspicious signal is not proof of fraud.
- A document that passes every automated check is not guaranteed to be
  genuine.
- A valid digital signature shows that the signed bytes have not changed
  and identifies the signing certificate. It does not prove that the
  document's claims are true, or that the signer had authority to make
  them.
- Consequential decisions must be reviewable by a person.

The project does **not** bypass CAPTCHAs, access controls or paid
services, and does not scrape registry data without permission. Registry
checks (for example, Nigeria's Corporate Affairs Commission) are made only
through authorized providers, and an unverified lookup is never reported
as a successful check.

## Product principles

1. **Open source and transparent:** source code, architecture,
   limitations and detection methods are published, where that does not
   create avoidable abuse risks.
2. **Self-hostable:** runs on infrastructure you control.
3. **Privacy by design:** minimal collection, restricted access, defined
   retention, and no third-party processing without explicit
   configuration.
4. **Evidence-led results:** every finding says which check ran, what it
   found and how confident it is.
5. **Human review:** high-impact or uncertain results can be reviewed and
   challenged.
6. **Modular:** enable only the capabilities you need.
7. **Provider-neutral:** no single paid service or registry is required.
8. **Accessible:** a straightforward web interface, a documented API and
   sensible defaults.

## Planned capabilities

| Area | What it does |
| --- | --- |
| Ingestion | Validated PDF, PNG and JPEG uploads, SHA-256 fingerprints, private storage |
| Metadata | PDF and image metadata, treated as a signal and not as proof of origin |
| OCR | Text from digital and scanned documents, with page references and confidence |
| Forensics | Image and PDF anomaly indicators, each with its evidence and limitations |
| Signatures | PDF signature and certificate-chain validation |
| Classification | Document type, with confidence and alternatives |
| Business identity | Checks against authorized registry providers, through adapters |
| Cross-document | Field consistency across a set of documents, with explanations |
| Review | Reviewer decisions, corrections and challenges |

Supported formats and limits are listed in
[docs/supported-formats.md](docs/supported-formats.md).

## Planned technology

- **Backend:** Python, FastAPI, Pydantic, SQLAlchemy, Alembic
- **Jobs:** Celery with Redis
- **Data:** PostgreSQL; local or S3-compatible object storage
- **Document processing:** pypdf, pdfminer.six, pikepdf, pyHanko,
  Tesseract, Pillow, OpenCV
- **Frontend:** React and Next.js
- **Deployment:** Docker Compose

The reasons behind these choices are in
[docs/architecture/decisions/](docs/architecture/decisions/).

## Getting started (contributors)

Requirements: Git, and Python 3.12 or newer.

```bash
git clone <repository-url> document-verification
cd document-verification

python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

pip install -e ".[dev]"
pre-commit install

# Run the same checks as CI
ruff check .
ruff format --check .
pytest
```

All three commands should pass on a fresh clone. If they don't, please
[open an issue](CONTRIBUTING.md#reporting-bugs).

Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Roadmap

| Phase | Milestone |
| --- | --- |
| **0** | **Project foundation (current)** |
| 1 | FastAPI foundation: authentication and a tenant-scoped data model |
| 2 | Document ingestion and a minimal worker |
| 3 | Metadata extraction |
| 4 | OCR |
| 5–6 | Image and PDF forensics |
| 7 | Digital signatures |
| 8 | Classification |
| 9 | Business identity providers |
| 10 | Cross-document checks |
| 11 | Web application and human review |
| 12 | Processing hardening |
| 13 | Security and deployment |
| 14 | Community beta |

The MVP release covers Phases 0–4.

## Documentation

- [Architecture overview](docs/architecture/overview.md)
- [Architecture decision records](docs/architecture/decisions/)
- [Threat model](docs/security/threat-model.md)
- [Supported formats and limits](docs/supported-formats.md)

## Security

Please do not report vulnerabilities in public issues. See
[SECURITY.md](SECURITY.md).

## Licence

Licensed under the [Apache License, Version 2.0](LICENSE). See
[NOTICE](NOTICE).
