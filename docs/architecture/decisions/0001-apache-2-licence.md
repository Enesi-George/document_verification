# 0001. License the project under Apache-2.0

- **Status:** Accepted
- **Date:** 2026-12-21

## Context

The project is meant for individuals, small businesses, enterprises and
non-profits, and much of its value comes from organizations adopting it
and extending it in their own deployments. The licence has to be chosen
before outside contributions are accepted, and it limits which
dependencies we can bundle.

## Decision

The project is licensed under the **Apache License, Version 2.0**.

## Consequences

- Organizations can use, modify and self-host the platform, including
  commercially, with few obligations beyond keeping the notices.
- Contributors grant a patent licence for their contributions (section
  3), which matters in a field with document-forensics patents.
- Anyone may build closed, proprietary versions. We accept this in
  exchange for wider adoption.
- **The default build must not include copyleft dependencies that would
  impose stronger terms**, in particular AGPL-only libraries such as
  PyMuPDF. See [ADR 0003](0003-pdf-and-signature-libraries.md).
- Each new dependency's licence is checked during review (see
  CONTRIBUTING.md).
- This decision is a governance decision. Maintainers should confirm it
  with appropriate legal advice before the first public release.

## Alternatives considered

- **MIT:** simpler, but has no explicit patent grant.
- **AGPL-3.0:** would make PyMuPDF usable, and would make hosted
  modifications open, but discourages adoption by many organizations we
  want to reach.
