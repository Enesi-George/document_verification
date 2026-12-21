# Security policy

This project processes identity, financial and business-confidential
documents, so we take vulnerability reports seriously.

## Reporting a vulnerability

**Do not open a public issue, discussion or pull request for a security
problem.**

Report it privately with GitHub's private vulnerability reporting: open
the repository's **Security** tab and choose **Report a vulnerability**.

Please include:

- the affected component and version, or the commit;
- steps to reproduce, using synthetic documents only;
- the impact you expect, such as cross-tenant access, code execution
  through a malformed file, or exposure of personal data;
- any suggested fix.

## What to expect

| Step | Target time |
| --- | --- |
| Acknowledgement | within 5 working days |
| Initial assessment | within 10 working days |
| Fix or mitigation plan | depends on severity; we will keep you informed |

We will credit you in the release notes unless you would rather not be
named. Please give us a reasonable time to release a fix before
disclosing the problem publicly.

## Scope

In scope:

- authentication, authorization and tenant-isolation flaws;
- remote code execution or denial of service through crafted files
  (malformed PDFs or images, decompression bombs, parser crashes);
- exposure of documents, extracted text or personal data;
- path traversal and storage-key guessing;
- insecure defaults in the published Docker deployment.

Out of scope:

- a forged document that passes the forensic checks. Detectors produce
  signals and can be evaded; please report these as a **Detector
  proposal** issue, without attaching real documents;
- problems in third-party dependencies that are already publicly known
  (report them upstream);
- deployments whose operators changed the secure defaults.

## Supported versions

The project has not released a version yet. Until version 1.0, security
fixes are made only on the `main` branch.

## Safe harbour

We will not take legal action against good-faith research that follows
this policy, avoids privacy violations and service disruption, and uses
only your own test instances and synthetic data.
