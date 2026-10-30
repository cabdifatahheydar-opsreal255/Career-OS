## French CV style sources — 2026-10-14

- Added four original user-supplied PDF style references, FR-S01 through FR-S04, under templates/cv/fr/.
- Added a French selection/adaptation guide and source hashes; linked the template and canonical design indexes.
- Marked all files as visual examples only, with known content/layout defects documented. No runtime behavior changes.

## French workflow integration — 2026-10-14

- Automatically check explicitly French CVs on registration/export and generate review reports/packets.
- Route pending reviews through the planner; bind French review PASS to artifact bytes and reject stale approval at final release.
- Handle empty, corrupt, missing and unsupported inputs as blocked reviews.
- Repository validator and 31 tests pass; no new Python dependency.

# French reference pack — 2026-10-14

Added French source provenance and writing/design guidance, conservative preflight checks, and 14 sanitized regression scenarios. Checks flag reversed dates, repeated experience/profile content, software placeholders, and reviewer-confirmed role mismatches. Standalone CLI; no new dependencies or gate changes.

# Changelog

All material Career OS changes should be recorded here.

## v5.0-draft

### Added
- Evidence Density Engine concept.
- Professional Profile Composer.
- Cover Letter Hook + Compression rules.
- Left-aligned chronology presentation default.
- Page Utilization Engine.
- ATS evidence-in-context policy.
- Cross-version regression as a mandatory release control.
- Cross-document story consistency.
- Privacy default excluding real candidate PII from repository storage.
- Dedicated v5 composition specification and gate.

### Changed
- ATS scores are explicitly retrievability estimates, not employer scores or eligibility.
- Newest document version is no longer assumed to be the best.
- CV and cover-letter architecture are treated as separate products.
- One-page layout is evaluated for intentional page usage, not merely page count.

## Unreleased

### Changed — mandatory cover-letter hook and business-letter reviews
- Load current canonical rules and record an evidence/hook/layout preflight before writing.
- Block generic application openings and CV identity headers without a documented explicit employer instruction or user override.
- Separate truthful evidence of relevance from unresolved full-role eligibility.
- Clarify that the production identity/contact header applies to CVs only.
- Add specialist `review-cover-letter` packets and artifact-bound `cover_letter_hook` / `cover_letter_layout` release gates; edits/exports require fresh review.
- Add regression coverage for absent/stale reviews and required review attestations. No real candidate information is stored in examples or tests.

### Added — v5.2 operational pipeline
- Normalized evidence and vacancy ingestion.
- Public vacancy source fetching with visible-text capture.
- Deterministic Career OS fit scoring from explicit match classes.
- Positioning ingestion.
- Artifact registration.
- Operational ATS retrievability scoring.
- Cross-version protected-evidence and date regression checks.
- LibreOffice PDF rendering adapter.
- Poppler-based render-QA asset generation.
- End-to-end next-action planner via `run-application`.
- Runtime schemas for evidence, vacancy and positioning packets.
- Expanded execution-layer tests.

### Changed
- AI packet creation no longer falsely marks a semantic stage as completed.
- Artifact QA machine checks stop at PASS_WITH_WARNING until rendered pages are visually inspected.
- Runtime gate statuses now include NOT_RUN explicitly.

### Added
- Provider-independent Career OS execution layer using `python -m career_os`.
- Repeatable commands for new applications, CV audits, CV builds, cover letters, ATS checks, render QA and final release.
- Machine-readable execution packets and local application state.
- Deterministic final-release blocking unless hard gates pass.
- Runtime gate updates and command discovery.
- `.career-os/` privacy-safe runtime workspace excluded from Git.
- Execution-layer unit tests.

### Added
- Professional profile / summary writing standard with rejected and preferred examples.
- Profile regression checks to prevent keyword-dump summaries and status inflation.
- Evidence-preservation and cross-version regression gate.
- Quantified-claim verification gate.
- Cross-document consistency gate.
- Content-integrity data objects and workflow stages.
- Mandatory fixed one-page CV and cover-letter production standard with PASS/FAIL release controls.
- Contact-row integrity rules for fully visible name, phone and email.
- Page-balance QA to block giant empty lower regions and excessive top compression.
- Mandatory post-export ATS text extraction and rendered visual inspection.

### Added
- Dedicated private Career OS repository.
- Product-style repository architecture.
- 16 specialist skill modules migrated from the Project Vault.
- Structured reference corpus migrated.
- CV Visual Design Library with nine design archetypes.
- Architecture, workflow, quality, evidence, localization and source-governance documentation.
- Repository validation workflow and machine-readable schemas.
- Private-source integrity tracking.

### Changed
- Career OS is now isolated from unrelated projects.
- The Project Vault will become an index rather than the Career OS working repository.
- CV design selection is explicitly subordinate to employer, market and ATS constraints.

### Pending
- Upload the original binary reference documents and CV-template source files listed in the integrity manifests.
- Add further automated date-integrity and artifact-extraction regression checks.
- Add stable release tags after the first post-migration verification.




## Get job done cover-letter style — 2026-10-30

- Name the existing question-led alternative Get job done style; retain direct_questions as a compatibility alias.
- Pair it with Evidence-led professional for job and university motivation-letter requests unless one style is explicitly selected.
- Use normal role/programme application subjects instead of the earlier Different Application prefix.
- Add sanitized EN/FR templates, admissions adaptation, execution-packet style metadata and focused regression tests.
- Preserve the single selected-letter release slot and artifact-bound review gates; add no applicant PII or application artifacts to the repository.
