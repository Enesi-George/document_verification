# Contributing

Thank you for helping. This project handles sensitive documents and
reports findings that can affect people, so we ask for care as well as
code.

## Ground rules

- Be respectful. Everyone taking part follows the
  [Code of Conduct](CODE_OF_CONDUCT.md).
- **Never commit real personal documents**, including your own: no IDs,
  bank statements, certificates or invoices. Use synthetic documents,
  public-domain documents, or documents you are explicitly authorized to
  share. Record where every test fixture came from (see
  [Test data](#test-data)).
- Report security problems privately, as described in
  [SECURITY.md](SECURITY.md), and never in public issues.
- Describe results as signals, not verdicts. Code, messages and
  documentation must never present one check as proof that a document is
  forged or genuine.

## Reporting bugs

Open an issue using the **Bug report** template. Include the steps to
reproduce it, what you expected, and what happened. If the bug involves
a document, attach a synthetic example that reproduces it, never the
original.

## Proposing features or detectors

1. Open an issue using the **Feature request** or **Detector proposal**
   template.
2. Agree the scope and acceptance criteria with a maintainer before you
   write substantial code.
3. Detector proposals must explain the expected false positives, and how
   the detector will be evaluated.

Issues labelled `good first issue` are suitable for new contributors.

## Development setup

See [Getting started](README.md#getting-started-contributors) in the
README.

## Pull request workflow

1. Create a focused branch from `main`, for example
   `feat/pdf-metadata` or `fix/upload-size-check`.
2. Make your change, with tests and documentation.
3. Run the checks locally:

   ```bash
   ruff check .
   ruff format --check .
   pytest
   ```

4. Open a pull request and fill in the template.
5. At least one maintainer reviews and approves it before it is merged.
6. Add user-visible changes to [CHANGELOG.md](CHANGELOG.md) under
   **Unreleased**.

Keep each pull request to one logical change. Large changes should begin
as an issue or an architecture decision record (see below).

## Definition of done

A change is not complete just because the endpoint works. Each feature
needs:

1. Clear requirements, normally in the linked issue.
2. Documented API behaviour.
3. Input validation and authorization.
4. Unit and integration tests.
5. Security considerations, noted in the pull request.
6. Error handling.
7. Logging that contains no document contents or unnecessary personal
   data.
8. A user-facing explanation of the result and its limitations.
9. Updated documentation.
10. Maintainer review.

**Forensic detectors** also need a described test dataset, evaluation
results (true and false positives and negatives, precision and recall),
documented known limitations, and output that keeps signals separate from
conclusions.

## Architecture decisions

Significant technical decisions are recorded as architecture decision
records (ADRs) in
[docs/architecture/decisions/](docs/architecture/decisions/). To propose
a change, copy the template, give it the next number, and open a pull
request with the status `Proposed`.

## Test data

Every fixture document must have an entry in a `PROVENANCE.md` file
beside it, giving:

- where it came from (synthetic, public domain, or authorized source);
- the licence or permission that covers it;
- how it was generated or modified, if it is a manipulated sample.

Pull requests with fixtures of unknown origin will not be merged.

## Commit messages

Use short, imperative subjects, such as `Add SHA-256 fingerprinting`.
Explain the reason for the change in the body when it isn't obvious.

## Licensing of contributions

This project is licensed under Apache-2.0. Under section 5 of the
licence, any contribution you intentionally submit is provided under the
same licence. Only submit work that you have the right to license this
way. Check that any new dependency has a compatible licence: we do not
add AGPL or GPL dependencies to the default build (see
[ADR 0003](docs/architecture/decisions/0003-pdf-and-signature-libraries.md)).
