# Career OS — Universal AI Onboarding Guide

## Goal

Any capable AI coding or agent system should be able to enter this repository, understand the architecture, and work safely without requiring prior conversational context.

The repository itself is the system of record.

## Supported agent entry points

Career OS provides native instruction entry points for:

- OpenAI Codex / coding agents → `AGENTS.md`
- Anthropic Claude / Claude Code → `CLAUDE.md`
- Google Gemini coding agents → `GEMINI.md`
- GitHub Copilot → `.github/copilot-instructions.md`
- Cursor / generic IDE agents → `.cursor/rules/career-os.mdc`
- Generic AI tools → `AI-ENTRYPOINT.md`

These files are adapters. They point to the same canonical source documents and must not define conflicting system behavior.

## Canonical sources of truth

Read in this order:

1. `SYSTEM.md` — non-negotiable system contract
2. `docs/V5-SPECIFICATION.md` — v5 product behavior
3. `docs/ARCHITECTURE.md` — architecture
4. `docs/WORKFLOW.md` — stage sequence
5. `docs/DATA-MODEL.md` — shared state objects
6. `docs/QUALITY-GATES.md` — pass/fail gates
7. `skills/career-os/SKILL.md` — orchestration contract
8. relevant specialist `skills/*/SKILL.md`
9. relevant quality-gate files under `skills/quality-gates/`
10. tests under `tests/`

## First-task protocol

When an AI enters this repository:

1. Read this guide and its platform adapter.
2. Read `SYSTEM.md`.
3. Read `docs/V5-SPECIFICATION.md`.
4. Identify the earliest owning component for the requested change.
5. Inspect only the relevant specialist and gate files.
6. Create a focused branch for material changes.
7. Modify canonical logic first, documentation second, validation/tests third.
8. Never place real candidate PII into the repository unless explicitly authorized.
9. Run repository validation after changes.
10. Summarize changed files, tests and unresolved risks.

## Change ownership

Use the earliest-owner rule:

- evidence / factual integrity → Evidence Investigator
- candidate chronology / profile → Candidate Profile Architect
- vacancy facts → Vacancy Intelligence
- fit / eligibility → Fit & Gap
- positioning → Positioning Strategist
- market rules → International Market
- CV content/layout → Resume/CV Architect
- cover letters/forms → Application Writing
- ATS parsing/retrievability → ATS
- generic/formulaic prose → Human Voice
- adversarial hiring review → Red Team
- rollback routing → Correction Router
- PDF/DOCX render integrity → Artifact QA
- release decision → Final Release
- external send → Submission Manager

## Hard constraints

Never:
- fabricate candidate facts;
- hide eligibility gaps;
- convert unsupported skills into facts;
- invent dates or metrics;
- copy sample-candidate claims;
- treat ATS score as hiring probability;
- weaken evidence while polishing prose;
- commit secrets, tokens, passwords or candidate PII;
- submit externally without explicit user authorization.

## v5 composition principles

- Specific evidence beats polished vagueness.
- Newer versions must pass regression checks.
- CV and cover letter are separate products.
- CV chronology is left-aligned by default.
- Professional profiles are short introductions, not compressed CVs.
- Cover letters use evidence-led hooks and remain concise.
- One-page output must use space intentionally.
- ATS keywords should be supported in context, not only listed.

## Validation

Minimum structural check:

`python tests/validate_repository.py`

Also run any more specific tests affected by the change.

## Pull requests

For material changes, PR body should include:
- problem;
- root owning component;
- files changed;
- behavior before/after;
- tests run;
- privacy impact;
- migration/backward-compatibility impact;
- unresolved items.


## Execution layer

When the requested work maps to a Career OS command, prefer the repository command interface instead of inventing an ad-hoc workflow.

Use:

`python -m career_os list-commands`

Then run the appropriate command:
- `new-application`
- `audit-cv`
- `build-cv`
- `build-cover-letter`
- `run-ats`
- `render-qa`
- `final-release`
- `set-gate`
- `status`

The command writes runtime state and task packets under `.career-os/`, which is ignored by Git because it may contain candidate PII.

An AI agent should execute the generated packet using the canonical specialist skill and quality gates, then record gate status with `set-gate`.


## v5.2 operational commands

The execution layer now includes deterministic operations for evidence/vacancy ingestion, fit scoring, ATS retrieval scoring, version regression, rendering adapters and next-action planning.

Before inventing a manual workflow, run:

`python -m career_os list-commands`

For an existing application, prefer:

`python -m career_os run-application --id <application-id> --create-packet`

This returns the next valid step based on runtime state.

Do not mark a semantic AI task complete merely because its execution packet was generated. Completion requires the owning specialist's output and the relevant gate update.
