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

Exit 2 means detected errors, exit 1 means invalid input, exit 0 means no deterministic errors. `REVIEW_REQUIRED` still requires specialist review. A clean result never grants final release or certifies ATS compatibility. Output includes the exact input fingerprint and coverage; rerun after every edit. The standalone command never sets gates. The integrated workflow below adds an artifact-bound French CV review gate for applications marked `fr`.

## Integration into specialist work

International Market owns this reference pack. Candidate Profile reviews dates/duplicates; Resume/CV and Human Voice review profile alignment/repetition; ATS and Artifact QA verify exported reading order and layout. Before producing French CVs, read `WRITING_AND_DESIGN.md`, normalize the candidate's own evidence, run the command, and resolve or explain every finding. Review the actual PDF visually and by extraction afterward.

The four example pages in the multi-design PDF are separate candidates, not one four-page CV. Do not run duplicate or chronology analysis across unrelated candidates. Tests contain fictional fragments only; they do not depend on the PDFs, a network connection, a model, or personal information.

## Scope and remaining work

This release provides reference guidance, source provenance, deterministic checks and regression tests. Layout specifications are not executable DOCX/PDF templates. Semantic role fit, truth verification and visual inspection remain specialist tasks. French CV approvals are now invalidated on registration/export and checked against current file bytes at final release. Other languages and existing ATS scoring are unchanged.


## Automatic document workflow

Choose French when creating an application or registering its CV:

```sh
python -m career_os new-application --id demo --job-title Analyste --employer Exemple --language fr
python -m career_os register-artifact --id demo --kind cv --path cv.pdf
# For an existing application, add --language fr to register-artifact.
python -m career_os review-french-cv --id demo
```

Registration and PDF export automatically extract text, save `reports/french-cv.json`, create `packets/review-french-cv.json`, and invalidate previous French review/final release. Registration succeeds when the file is stored, even if its report is blocked; inspect the report and state. `review-french-cv` returns 2 for blocked preflight and 0 when human review may proceed. The planner routes pending or stale French reviews to this command.

Supported extraction: PDF (Poppler `pdftotext` required), DOCX and existing text formats. Unreadable, empty, corrupt or unsupported files produce a blocked report. Images need OCR outside this command. There is no new web upload screen.

Automated text checks do not infer structured job records. Review chronology, duplicate jobs, role alignment and rendered layout against the source. The standalone JSON checker can additionally check normalized experience records. After the specialists actually complete their review, record substantive notes with `set-gate --id demo --gate french_cv --status PASS --notes "<completed review findings>"`. PASS is refused for deterministic/extraction errors; it binds the review to the current CV bytes. Final release still requires every other mandatory gate.

Existing applications retain their behavior until explicitly marked French. Language is never guessed from names or nationality.
