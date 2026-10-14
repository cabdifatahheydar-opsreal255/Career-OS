# Implementation and validation — 14 October 2026

Additive change for Career OS, based on source snapshot 6fa687c9675053b4adfc151bcdc92fd1c1e19e4b.

## What changes

International Market gains a French reference pack with provenance and two design specifications. Candidate Profile and Resume reviewers gain a standalone preflight checker for normalized CV JSON. Automated regression fixtures reproduce observed sample errors using fictional content. No source CV identities or PDF contents are bundled.

## Validation

`python -m unittest discover -s tests -v`: 22 tests passed (15 existing and 7 new test methods; one new method exercises 14 fixture scenarios).

The full repository structural validator cannot pass in the partial local audit checkout: required root documentation is absent. Run `python tests/validate_repository.py` in the complete repository before merge. This is an unverified repository gate, not a claimed pass.

## Install and run

Copy the archive's `career_os`, `reference_modules`, and `tests` directories into the repository root, preserving existing files. Only new paths are included. Review any collisions before replacing files.

Run:

```sh
python -m unittest discover -s tests -v
python tests/validate_repository.py
python -m career_os.french_review --input tests/fixtures/french/example-input.json
```

Review `findings` and `coverage` even when exit code is zero. Exit 2 means deterministic errors; exit 1 means invalid input; exit 0 may still require human review. The command does not extract PDF content: supply one candidate's normalized JSON at a time. Never concatenate the four separate sample CVs into one candidate.

## Limits and next integration step

The CLI is standalone. It does not yet run automatically on upload or write approval gates. Connect it to the ingestion pipeline after extraction and route findings to the owning reviewers. Rendered layout, semantics, unsupported date notation, and future dates still need human review. The design specifications are not executable rendering templates. Existing ATS heading/keyword behavior and CV approval invalidation are separate follow-up fixes.

## Proposed changelog entry

Added French writing/design references, source provenance, conservative preflight checks, and sanitized regression fixtures for reversed dates, repeated experience records, repeated profile sentences, software placeholders, and reviewer-confirmed title/profile mismatch. No migration or new dependency required.
