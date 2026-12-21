# Supported formats and limits

> Applies to the MVP (Phases 0–4). Every limit below can be configured
> by the operator. The values shown are the defaults.

## Accepted formats

| Format | Media type | File signature (magic bytes) | Notes |
| --- | --- | --- | --- |
| PDF | `application/pdf` | `%PDF-` | Digital and scanned PDFs; encrypted PDFs are rejected in the MVP |
| PNG | `image/png` | `89 50 4E 47 0D 0A 1A 0A` | Animated PNG: only the first frame is analysed |
| JPEG | `image/jpeg` | `FF D8 FF` | EXIF metadata is extracted where present |

A file is accepted only when **all** of these agree:

1. The extension is one of `.pdf`, `.png`, `.jpg` or `.jpeg`.
2. The declared media type matches the extension.
3. The file signature matches the media type.
4. The file parses successfully in the sandboxed worker.

Any mismatch rejects the file with a clear error. Rejected files are
deleted, not kept.

## Default limits

| Limit | Default | Setting |
| --- | --- | --- |
| Maximum upload size | 10 MB | `MAX_UPLOAD_SIZE_MB` |
| Maximum PDF pages | 100 | `MAX_DOCUMENT_PAGES` |
| Maximum image pixels | 50 megapixels | `MAX_IMAGE_PIXELS` |
| Maximum processing time per job | 300 seconds | `JOB_TIMEOUT_SECONDS` |

## Not supported in the MVP

- Word, Excel and other office formats.
- HEIC, TIFF, WebP and GIF images. TIFF is a likely candidate for a later
  release, because scanners use it.
- Password-protected or encrypted PDFs.
- ZIP archives or other containers.

Requests for new formats should open a **Feature request** issue that
explains the use case.
