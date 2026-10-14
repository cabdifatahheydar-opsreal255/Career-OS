# French reference pack v1

This pack turns the four PDFs supplied on 12 October 2026 into reusable review guidance and sanitized regression cases. AVIF is excluded at the user's request. Source files remain references, never candidate evidence.

## Contents

- `sources.json`: filenames, page counts, SHA-256 fingerprints, source status and permitted uses.
- `WRITING_AND_DESIGN.md`: French writing workflow, two proposed layout specifications and source-specific cautions.
- `REGRESSION_CASES.md`: observed failures, ownership and required behavior.
- `../../career_os/french_review.py`: optional deterministic review command.
- `../../tests/test_french_review.py`: executable regression and negative-control tests.

## Run

From the Career OS repository root:

```sh
python -m career_os.french_review --input normalized-cv.json
python -m unittest discover -s tests -p 'test_french_review.py'
```

The command accepts a JSON object with `text` (string), `experiences` (list of objects with `role`, `employer`, `start`, `end` strings), and optional `role_alignment_review` (`not_reviewed`, `aligned`, `mismatch`, `transition_explained`). Unknown dates remain unknown; do not fill them from a template. Dates support years, MM/YYYY, ISO dates, French month/year and common current-role markers. See the tests for fictional inputs.

Exit 2 means detected errors, exit 1 means invalid input, exit 0 means no deterministic errors. `REVIEW_REQUIRED` still requires specialist review. A clean result never grants final release or certifies ATS compatibility. Output includes the exact input fingerprint and coverage; rerun after every edit. This additive command does not change existing release gates.

## Integration into specialist work

International Market owns this reference pack. Candidate Profile reviews dates/duplicates; Resume/CV and Human Voice review profile alignment/repetition; ATS and Artifact QA verify exported reading order and layout. Before producing French CVs, read `WRITING_AND_DESIGN.md`, normalize the candidate's own evidence, run the command, and resolve or explain every finding. Review the actual PDF visually and by extraction afterward.

The four example pages in the multi-design PDF are separate candidates, not one four-page CV. Do not run duplicate or chronology analysis across unrelated candidates. Tests contain fictional fragments only; they do not depend on the PDFs, a network connection, a model, or personal information.

## Scope and remaining work

This release provides reference guidance, source provenance, deterministic checks and regression tests. Layout specifications are not executable DOCX/PDF templates. Semantic role fit, truth verification and visual inspection remain specialist tasks. It does not fix the separate stale-CV-release defect or replace the existing ATS scorer; those require dedicated changes and integration tests.
