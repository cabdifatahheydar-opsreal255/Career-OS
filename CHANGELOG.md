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
