# 0003. Use permissively licensed PDF and signature libraries

- **Status:** Accepted
- **Date:** 2026-12-21

## Context

PyMuPDF is fast and capable, but it is available only under AGPL-3.0
or a commercial licence. The project is Apache-2.0
([ADR 0001](0001-apache-2-licence.md)), and a default build that bundled
PyMuPDF would put AGPL obligations on everyone who distributes it.

## Decision

The default build uses:

| Need | Library | Licence |
| --- | --- | --- |
| PDF metadata and basic text | pypdf | BSD-3-Clause |
| Detailed text layout and positions | pdfminer.six | MIT |
| PDF object structure, incremental updates | pikepdf | MPL-2.0 |
| Digital signatures and certificate validation | pyHanko | MIT |
| Image processing | Pillow / OpenCV | MIT-CMU / Apache-2.0 |
| OCR | Tesseract (through a wrapper) | Apache-2.0 |

Page rendering, which some forensic checks and the OCR of scanned PDFs
need, will be chosen in Phase 4 from licence-compatible options (for
example pypdfium2, under Apache-2.0/BSD-3-Clause). It gets its own ADR.

## Consequences

- No copyleft dependency is in the default build.
- Several libraries are needed where PyMuPDF alone would do. The
  `metadata`, `ocr` and `forensics` modules hide them behind small
  internal interfaces.
- If someone wants PyMuPDF, it may only be added as an optional,
  separately installed plugin, with its licence clearly documented, and
  never as a default dependency.
- Licences must be checked again whenever a version is upgraded.

## Alternatives considered

- **PyMuPDF by default:** rejected, because it is incompatible with the
  goals of ADR 0001.
