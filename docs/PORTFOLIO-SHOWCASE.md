# Career OS — Portfolio showcase

![Career OS original project cover](../assets/portfolio-hero.svg)

**A private, evidence-first career application operating system with 16 specialist agents and a provider-independent Python execution layer.**

> Not a hiring guarantee. Not an external application submission service without explicit user approval. Candidate claims require supporting evidence.

## Start in the right place

| I want to… | Read |
|---|---|
| Understand the system | [README](../README.md), [architecture](ARCHITECTURE.md) |
| Start a job application | [Quick start](QUICKSTART.md) |
| Let an AI assistant understand the project | [AI entrypoint](../AI-ENTRYPOINT.md), [agent guide](../AGENTS.md) |
| Understand specialist ownership | [Agent registry](../agents/README.md), [specialists](SPECIALISTS.md) |
| Review the quality methodology | [Quality gates](QUALITY-GATES.md) |
| Find executable code | [Python package](../career_os/) |
| Run repository tests | [Test instructions](../tests/README.md) |
| Review privacy rules | [Privacy](../PRIVACY.md) |

## How it works

Evidence → vacancy validation → fit and positioning → CV and letter drafting → ATS / human voice checks → artifact QA → release review → optional authorized submission.

The 16 specialist agents are **workflow roles with canonical skills**, not independently verified autonomous agents running in parallel. See the existing [system documentation](../SYSTEM.md) for implementation boundaries.

## What makes it useful

- Evidence states prevent unsupported qualifications or invented metrics becoming factual claims.
- Eligibility is reviewed separately from ATS retrievability and writing quality.
- CV and cover-letter output is reviewed for factual consistency and readable presentation.
- Submission is a separate, explicit authorization step.
- AI agents have a shared [canonical entry point](../AI-ENTRYPOINT.md), alongside tool-specific instructions.

## Verification

Run the existing repository contract and unit tests:

```bash
python tests/validate_repository.py
python -m unittest discover -s tests -p 'test_*.py'
python tests/verify_binary_sources.py
```

A successful repository check does **not** prove hiring results, universal AI interoperability, or document correctness in every case.

## Design notes

See [Portfolio design rules](PORTFOLIO-DESIGN.md). All illustrations in this presentation are conceptual, original SVG assets and not simulated evidence of application outcomes.

## Publication safety

The repository contains reference documents, CV templates, and potentially sensitive career workflow material. Keep it private; review redistribution rights and any personal information before considering public release.
