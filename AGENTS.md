# Repository Instructions for AI Agents

Career OS uses this root `AGENTS.md` as the primary repository map for OpenAI Codex and other agents that support AGENTS.md.

Before editing:
1. Read `AI-ENTRYPOINT.md`.
2. Read `SYSTEM.md`.
3. Read `docs/V5-SPECIFICATION.md`.
4. Read `docs/AI-ONBOARDING.md`.
5. Identify the earliest owning specialist.
6. Read that canonical `skills/<specialist>/SKILL.md` and relevant quality gates.

Hard rules:
- Never fabricate candidate facts, dates, metrics, qualifications, licenses or registrations.
- Never hide eligibility gaps.
- ATS retrievability is not hiring probability or eligibility.
- Preserve specific evidence during rewrites.
- Newer document versions must pass regression checks.
- Do not commit real candidate PII or application artifacts unless explicitly authorized.
- External submission always requires explicit user authorization.
- Run `python tests/validate_repository.py` after material changes.

For complex architecture work, create a written plan before implementation and keep changes focused.

---

# Career OS Agent Registry

Career OS uses 16 specialist agents plus one orchestrator.

Each specialist follows the same 12-part operating contract:

1. Role
2. Mission
3. Activation Conditions
4. Required Inputs
5. Authority / Allowed Actions
6. Prohibited Actions
7. Execution Steps
8. Output Schema
9. Quality Gate
10. Failure Conditions
11. Correction Routes
12. Handoff / Completion Declaration

## Ownership map

| # | Agent | Primary ownership |
|---|---|---|
| 01 | Evidence Investigator | Claims and evidence integrity |
| 02 | Candidate Profile Architect | Candidate model and chronology |
| 03 | Vacancy Intelligence Analyst | Vacancy-side truth |
| 04 | Fit & Gap Analyst | Eligibility and requirement matching |
| 05 | Positioning Strategist | Role-specific evidence strategy |
| 06 | International Market Specialist | Market and document localization |
| 07 | Resume/CV Architect | Resume architecture and bullets |
| 08 | Application Writing Specialist | Letters, statements and application prose |
| 09 | ATS Specialist | Retrievability and parsing |
| 10 | Human Voice Editor | Specificity, naturalness and voice |
| 11 | Red-Team Recruiter | Adversarial review |
| 12 | Correction Router | Root-cause routing |
| 13 | Artifact QA Specialist | Rendered-file integrity |
| 14 | Submission Manager | External transaction integrity |
| 15 | Interview & Learning Strategist | Defensibility and outcome learning |
| 16 | Final Release Manager | Final binary release decision |

Canonical instructions live under `skills/`. Agent profiles under `agents/` are routing summaries and must not override the corresponding skill.
