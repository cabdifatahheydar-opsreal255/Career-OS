# Career OS — AI Compatibility Matrix

Career OS is designed so different AI agents can work from the same repository without requiring private chat history.

| AI / Agent | Repository entry point | Status |
|---|---|---|
| OpenAI Codex | `AGENTS.md` | Native |
| Claude / Claude Code | `CLAUDE.md` | Native adapter |
| GitHub Copilot / Copilot coding agent | `.github/copilot-instructions.md` + `AGENTS.md` | Native |
| Gemini coding agents | `GEMINI.md` | Native adapter |
| Cursor | `.cursor/rules/career-os.mdc` | Repository adapter |
| ChatGPT with repository access | `AI-ENTRYPOINT.md` + canonical docs | Generic repository entry |
| Other coding agents | `AI-ENTRYPOINT.md` | Generic fallback |

## Portability principle

Platform-specific files contain only a short adapter.

They must point to canonical Career OS documents rather than duplicate the full system.

This prevents Claude, Codex, Copilot, Gemini, Cursor or another agent from developing different versions of Career OS behavior.

## Canonical hierarchy

1. `SYSTEM.md`
2. `docs/V5-SPECIFICATION.md`
3. `docs/ARCHITECTURE.md`
4. `docs/WORKFLOW.md`
5. `docs/DATA-MODEL.md`
6. `docs/QUALITY-GATES.md`
7. `skills/career-os/SKILL.md`
8. relevant specialist skill
9. relevant quality gate
10. tests

## What an AI may do directly

An AI with repository write access may:
- create a branch;
- inspect canonical documentation;
- modify the earliest owning component;
- add or update tests;
- update documentation;
- open a pull request;
- report validation results.

It may not:
- merge changes without the repository/user workflow allowing it;
- expose secrets;
- commit candidate PII by default;
- send external applications without explicit user authorization.

## New AI onboarding

For any AI system not listed above:

Prompt it with:

> Open this repository and read AI-ENTRYPOINT.md first. Follow the canonical source hierarchy in docs/AI-ONBOARDING.md. Do not infer Career OS behavior from chat history or from sample candidate files.

That is the universal fallback.
