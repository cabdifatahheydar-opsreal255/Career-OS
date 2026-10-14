# Implementation and validation — 14 October 2026

French reference pack and workflow integration for Career OS. Owner: Candidate Profile for chronology; International Market for references; Resume/CV and Artifact QA for document review.

Plan completed: build source-indexed guidance; reproduce observed errors with fictional fixtures; connect checks to registration/export/planner/release; validate repository and regression suite.

## Behavior

Applications explicitly marked `--language fr` automatically run preflight when a CV is registered or exported. Reports and specialist packets are saved in the private runtime workspace. A new `review-french-cv` command reruns checks. Human PASS requires notes and no deterministic/extraction errors. Reviews bind to current artifact bytes; edits, replacement and export require fresh review before final release.

The standalone normalized JSON checker remains available for structured chronology/duplicate checks. Text extraction does not infer structured experience records. Semantic alignment, truth and visual layout remain human responsibilities.

## Validation

Repository structure validator passes. 31 unittest tests pass, including 14 original fixture scenarios and nine workflow test methods for intake, DOCX extraction, failure handling, reviewer attestations, planning, export/replacement invalidation and in-place edits before release.

Original binary references are not downloaded or changed; their existing checksum verification remains in GitHub CI. No candidate artifacts or identities are committed.

## Compatibility

No new Python dependencies or automatic language detection. PDF extraction uses the existing Poppler requirement. Existing applications keep their behavior unless explicitly marked French. Design specifications are not executable templates. Existing ATS scoring and other-language CV approval behavior are outside this change.
