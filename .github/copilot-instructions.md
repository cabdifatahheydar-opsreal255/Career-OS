# GitHub Copilot repository instructions — Career OS

Career OS is a private, evidence-first system for career applications.

Before making changes:
1. Read `SYSTEM.md`.
2. Read `docs/V5-SPECIFICATION.md`.
3. Read `docs/AI-ONBOARDING.md`.
4. Identify the earliest specialist that owns the behavior.
5. Read its canonical `skills/<specialist>/SKILL.md`.

Repository rules:
- Never fabricate candidate facts, dates, metrics, qualifications, licenses or registrations.
- Keep eligibility separate from ATS/relevance scoring.
- Preserve specific evidence during rewrites.
- Newer document versions must pass regression checks.
- CV and cover letter have different composition rules.
- Do not commit candidate PII, application artifacts, secrets or tokens unless explicitly authorized.
- External submission requires explicit user authorization.
- For material changes, update validation/tests and CHANGELOG.
- Run `python tests/validate_repository.py` after changes.

For document-generation work, follow:
- `skills/quality-gates/V5_COMPOSITION_STANDARD.md`
- `skills/quality-gates/CV_COVER_LETTER_PRODUCTION_STANDARD.md`
- `skills/quality-gates/PROFESSIONAL_PROFILE_SUMMARY_STANDARD.md`
- `skills/quality-gates/COVER_LETTER_OPENING_HOOK_STANDARD.md`
- `skills/quality-gates/EVIDENCE_PRESERVATION_REGRESSION_GATE.md`
