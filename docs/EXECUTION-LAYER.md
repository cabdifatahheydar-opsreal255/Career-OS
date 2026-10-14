# Career OS v5.2 Operational Execution Layer

Career OS now combines deterministic local commands with AI-executed specialist tasks.

The runtime is provider-independent:

```bash
python -m career_os <command> ...
```

The repository remains the source of system logic. Candidate data and application runtime state stay under the ignored `.career-os/` workspace.

## Operational model

```text
Command
  ↓
Runtime state
  ↓
Deterministic operation OR AI execution packet
  ↓
Artifact / report
  ↓
Gate result
  ↓
Planner chooses next valid action
```

## End-to-end planner

```bash
python -m career_os run-application --id <id> --create-packet
```

This does not silently invent missing work. It inspects application state and returns the next valid action.

Examples:
- no evidence → `ingest-evidence`
- evidence not verified → `verify-evidence`
- no vacancy → `ingest-vacancy`
- no fit report → `score-fit`
- no positioning → `set-positioning`
- no CV → `build-cv`
- ATS not passed → `run-ats`
- regression not passed → `compare-versions`
- Artifact QA not passed → `render-qa`
- all gates passed → `final-release`

## Core commands

### new-application

```bash
python -m career_os new-application \
  --id example-role-2026 \
  --job-title "Data Analyst" \
  --employer "Example Org"
```

### ingest-evidence

Input is normalized JSON matching `schema/evidence-bundle.schema.json`.

```bash
python -m career_os ingest-evidence --id <id> --source evidence.json
```

Evidence ingestion does not automatically verify the claims. The `evidence_integrity` gate remains NOT_RUN until reviewed.

### verify-evidence

```bash
python -m career_os verify-evidence --id <id>
```

Creates an Evidence Investigator packet for an AI agent.

### fetch-vacancy

```bash
python -m career_os fetch-vacancy --id <id> --url "https://example.com/job"
```

Downloads visible page text and creates a vacancy-normalization packet.

If a site blocks automated fetching, save or copy the vacancy text manually and normalize it through the Vacancy Intelligence specialist.

### ingest-vacancy

Input is normalized JSON matching `schema/vacancy-bundle.schema.json`.

```bash
python -m career_os ingest-vacancy --id <id> --source vacancy.json
```

### score-fit

```bash
python -m career_os score-fit --id <id>
```

Computes Career OS deterministic fit scoring from explicit requirement match classes.

The scorer does not infer semantic matches by itself.

### set-positioning

```bash
python -m career_os set-positioning --id <id> --source positioning.json
```

Uses `schema/positioning.schema.json`.

### build-cv / build-cover-letter

```bash
python -m career_os build-cv --id <id>
python -m career_os build-cover-letter --id <id>
```

These create provider-independent AI task packets using canonical specialist rules.

### register-artifact

After an AI or document tool creates an artifact:

```bash
python -m career_os register-artifact --id <id> --kind cv --path final-cv.docx
```

Supported kinds:
- cv
- cover_letter
- application_email
- other

### run-ats

```bash
python -m career_os run-ats --id <id> --artifact final-cv.txt --target 90
```

Supported text extraction:
- TXT / MD / JSON
- DOCX using Python standard-library parsing
- PDF when `pdftotext` is installed

The result is an **internal ATS retrievability estimate**, not an employer score or hiring probability.

### compare-versions

```bash
python -m career_os compare-versions \
  --id <id> \
  --old cv-v1.docx \
  --new cv-v2.docx \
  --inventory protected-evidence.json
```

Detects:
- protected evidence loss;
- lost dates;
- added/removed lines.

Without a protected inventory the result is PASS_WITH_WARNING, not a final regression PASS.

### render-pdf

```bash
python -m career_os render-pdf --id <id> --artifact cv.docx --kind cv
```

DOCX conversion uses LibreOffice/soffice when installed.

### render-qa

```bash
python -m career_os render-qa --id <id> --kind cv
```

Uses Poppler tools when available:
- `pdfinfo` for page information;
- `pdftoppm` for page images;
- `pdftotext` for extraction.

Machine checks deliberately stop at PASS_WITH_WARNING because an AI/human must inspect the rendered page images before Artifact QA can become PASS.

### set-gate

```bash
python -m career_os set-gate \
  --id <id> \
  --gate artifact_qa \
  --status PASS \
  --notes "Rendered pages inspected; no clipping, broken dates or imbalance."
```

Allowed statuses:
- NOT_RUN
- PASS
- PASS_WITH_WARNING
- BLOCKED
- NOT_APPLICABLE

### final-release

```bash
python -m career_os final-release --id <id>
```

Release remains blocked until every hard gate is exactly PASS.

### status

```bash
python -m career_os status --id <id>
```

### list-commands

```bash
python -m career_os list-commands
```

## Deterministic vs AI work

Career OS intentionally separates them.

Deterministic:
- state management;
- JSON ingestion;
- fit arithmetic;
- ATS term retrieval scoring;
- text extraction where supported;
- version diffs;
- page rendering adapters;
- release gate enforcement;
- next-action planning.

AI/specialist:
- evidence interpretation;
- vacancy normalization;
- semantic requirement mapping;
- positioning;
- CV/cover-letter writing;
- Human Voice review;
- cross-document semantic consistency;
- visual judgment;
- positive success review.

This separation prevents a language model from silently bypassing hard system controls.

## Privacy

`.career-os/` is ignored by Git.

It may contain candidate PII and must remain outside repository commits unless the user explicitly authorizes storage.

# Cover-letter review enforcement

`build-cover-letter` packets include required pre-writing evidence, hook and layout checks. `review-cover-letter --id APP` produces specialist review instructions, not an automatic PASS. The planner selects this review when a registered letter lacks current reviews.

After checking the first two sentences against locked evidence and inspecting the rendered first page, record each result:

```sh
python -m career_os --workspace /path/to/runtime set-gate --id APP --gate cover_letter_hook --status PASS --notes 'Reviewed opening against claim IDs C1/C2 and need R1; truthful evidence-led hook, no qualification inflation.'
python -m career_os --workspace /path/to/runtime set-gate --id APP --gate cover_letter_layout --status PASS --notes 'Inspected rendered page 1: date, recipient, subject and salutation precede hook; candidate name/contact in signature, no CV header.'
```

These are illustrative notes, not review evidence to copy unexamined. Use BLOCKED and concrete correction notes when a check fails. PASS requires an existing registered letter and nonempty review notes. Its SHA-256 is captured automatically. `final-release` checks both reviews against the current artifact when a cover letter is present. Re-registration/export resets both; in-place edits invalidate their fingerprints. Applications without a cover letter do not acquire these two additional gates. This enforces recorded specialist review, not automatic language-quality judgment.



## French CV workflow

Use `--language fr` with `new-application` or `register-artifact` to enable automatic French preflight and current-artifact specialist review. See `reference_modules/french/README.md` for registration, reports, review attestations and release behavior. `review-french-cv --id <id>` reruns the checks without granting approval.
