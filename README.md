![Career OS architecture](assets/career-os-architecture.svg)

# Career OS

> **Career OS v5:** active on `main`. The system now includes universal AI onboarding, evidence-density/composition controls, regression protection, and a provider-independent operational execution layer.

**Career OS is a private, evidence-first operating system for building, auditing, releasing, submitting, and learning from high-quality career applications.**

It coordinates 16 specialist components across evidence, vacancy intelligence, fit analysis, positioning, market localization, CV/resume architecture, application writing, ATS retrievability, human voice, adversarial review, artifact QA, release control, submission integrity, and interview preparation.

> **Core principle:** Truth → Evidence → Market → Relevance → Positioning → Human Voice → Impact → ATS → Presentation → Submission → Learning

![Private](https://img.shields.io/badge/visibility-private-6f42c1)
![Architecture](https://img.shields.io/badge/architecture-16%20specialists-0969da)
![Quality](https://img.shields.io/badge/quality-gated-1f883d)
![Status](https://img.shields.io/badge/status-active-1f883d)

## Why Career OS

Most application workflows focus on writing. Career OS treats the entire application as a controlled system.

A polished CV can still fail because the dates are wrong, a claim is unsupported, the vacancy was misunderstood, the document uses the wrong market convention, ATS extraction breaks, the cover letter contradicts the CV, or the correct files are sent to the wrong destination.

Career OS is designed to catch those failures before submission.

### What makes it different

- **Evidence first.** Claims are classified before they are written.
- **Vacancy locked.** The job itself is normalized before fit is judged.
- **Eligibility is separate from fit.** A high fit score cannot hide a blocking requirement.
- **Market aware.** Country, sector, document type, privacy and presentation conventions are handled explicitly.
- **Human and machine readable.** ATS retrievability and recruiter readability are tested separately.
- **Design is controlled.** Attractive layouts never override chronology, extraction or readability.
- **Corrections route backward.** Problems are repaired at the earliest stage that caused them.
- **Release is not submission.** Final approval does not authorize an external send.
- **Learning is evidence weighted.** One rejection or silence does not rewrite the whole system.

## System flow

![Career OS workflow](assets/application-flow.svg)

```text
Evidence
  ↓
Candidate Profile
  ↓
Vacancy Intelligence
  ↓
Fit & Gap
  ↓
Positioning
  ↓
International Market
  ↓
Resume/CV + Application Writing
  ↓
ATS
  ↓
Human Voice
  ↓
Red Team
  ↓
Correction Router
  ↓
Artifact QA
  ↓
Positive Success Gate
  ↓
Final Release
  ↓
Submission
  ↓
Interview + Learning
```

## Specialist architecture

| # | Specialist | Owns |
|---|---|---|
| 01 | Evidence Investigator | Claims, provenance, confidence, ownership, metrics and contradictions |
| 02 | Candidate Profile Architect | Reusable profile, chronology, qualifications and skill evidence |
| 03 | Vacancy Intelligence Analyst | Vacancy truth, requirements, logistics and employer context |
| 04 | Fit & Gap Analyst | Eligibility, direct evidence, bridges, gaps and fit |
| 05 | Positioning Strategist | Evidence selection, differentiation and role-specific narrative |
| 06 | International Market Specialist | Country, sector, document and privacy conventions |
| 07 | Resume/CV Architect | Resume strategy, structure, bullets and render planning |
| 08 | Application Writing Specialist | Cover letters, forms, statements and recruiter messages |
| 09 | ATS Specialist | Retrievability, terminology and parsing |
| 10 | Human Voice Editor | Specific, natural, evidence-led writing |
| 11 | Red-Team Recruiter | Adversarial review from multiple hiring perspectives |
| 12 | Correction Router | Root-cause repair and minimal rollback |
| 13 | Artifact QA Specialist | Actual PDF/DOCX extraction, layout and version integrity |
| 14 | Submission Manager | Destination, attachments, authorization, confirmation and tracking |
| 15 | Interview & Learning Strategist | Defensibility, interview preparation and learning |
| 16 | Final Release Manager | Binary release approval or block |

Each specialist has a canonical skill under [`skills/`](skills/) and a lightweight routing profile under [`agents/`](agents/).

## Truth model

Candidate claims use five states:

```text
VERIFIED
USER_CONFIRMED
INFERRED
UNKNOWN
DO_NOT_USE
```

Only **VERIFIED** and **USER_CONFIRMED** claims may appear as definite facts.

Contradictions use:

```text
C0 none
C1 cosmetic
C2 minor
C3 material
C4 critical
```

A C4 contradiction blocks release.

## CV design system

Career OS includes nine visual archetypes:

1. Executive Clean Header
2. ATS Classic Professional
3. Academic One-Page Minimal
4. Experienced European Profile
5. Editorial French Minimal
6. Corporate Sidebar
7. Serif Clean ATS
8. Modern Creative Minimal
9. Modern Corporate Editorial

The design is selected **after** employer, market and ATS constraints are known.

When useful, Career OS can produce two versions with identical factual content:

- **ATS version:** conservative, linear and extraction-safe.
- **Human-first version:** stronger visual hierarchy while preserving evidence and chronology.

See [CV Design System](docs/CV-DESIGN-SYSTEM.md).

## Quality gates

Career OS does not use one magic score. Different stages answer different questions.

| Gate | Target |
|---|---:|
| Evidence Integrity | 80+ |
| Candidate Profile Reliability | 80+ |
| Vacancy Reliability | 80+ |
| Positioning Strength | 80+ |
| Market Confidence | 85+ |
| Resume Quality | 80+ |
| ATS Retrievability | 80+ |
| Human Voice | 82+ |
| Red Team | 80+ |
| Artifact QA | 90+ |
| Positive Success Gate | 90+ |
| Submission Readiness | 100% |

Hard failures override scores.

## Repository map

```text
Career-OS/
├── README.md
├── SYSTEM.md
├── AGENTS.md
├── CHANGELOG.md
├── SECURITY.md
├── PRIVACY.md
├── CONTRIBUTING.md
├── ROADMAP.md
│
├── agents/                  # Lightweight specialist routing profiles
├── skills/                  # Canonical specialist instructions
├── docs/                    # Architecture, workflow, models and standards
├── schema/                  # Machine-readable state contracts
├── reference_modules/       # Structured knowledge derived from approved sources
├── reference_documents/     # Canonical original source files and integrity manifests
├── templates/               # CV and application visual references
├── examples/                # Sanitized examples only
├── tests/                   # Repository and contract validation
├── assets/                  # Career OS-owned diagrams
└── archive/                 # Superseded material retained intentionally
```

## Quick start

For a new application:

1. Add or update candidate evidence.
2. Provide the vacancy text or URL.
3. Let Career OS freeze the vacancy and check eligibility.
4. Review fit, gaps and positioning before writing.
5. Generate the market-appropriate application package.
6. Run ATS, Human Voice, Red Team and Artifact QA.
7. Release only after all hard gates pass.
8. Submit only after explicit authorization.
9. Prepare interviews from the exact submitted artifacts.

See [Quick Start](docs/QUICKSTART.md) and [Workflow](docs/WORKFLOW.md).

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Methodology](docs/METHODOLOGY.md)
- [Specialists](docs/SPECIALISTS.md)
- [Quick Start](docs/QUICKSTART.md)
- [Workflow](docs/WORKFLOW.md)
- [Data Model](docs/DATA-MODEL.md)
- [Scoring](docs/SCORING.md)
- [Quality Gates](docs/QUALITY-GATES.md)
- [CV Design System](docs/CV-DESIGN-SYSTEM.md)
- [CV & Cover Letter Production Standard](docs/CV-COVER-LETTER-PRODUCTION-STANDARD.md)
- [Cover letter styles — Evidence-led professional and Get job done style](docs/COVER-LETTER-STYLES.md)
- [Content Integrity](docs/CONTENT-INTEGRITY.md)
- [Career OS v5 Specification](docs/V5-SPECIFICATION.md)
- [AI Onboarding](docs/AI-ONBOARDING.md)
- [AI Compatibility](docs/AI-COMPATIBILITY.md)
- [Execution Layer](docs/EXECUTION-LAYER.md)
- [Professional Profile / Summary Standard](docs/PROFESSIONAL-PROFILE-SUMMARY-STANDARD.md)
- [International Localization](docs/INTERNATIONAL-LOCALIZATION.md)
- [Source Governance](docs/SOURCE-GOVERNANCE.md)
- [Release Checklist](docs/RELEASE-CHECKLIST.md)
- [Repository Rules](docs/REPOSITORY-RULES.md)
- [Reference Library](docs/REFERENCE-LIBRARY.md)
- [Migration Report](docs/MIGRATION-REPORT.md)

## Reference philosophy

Career OS uses professional guidance and sample materials as **references**, never as candidate evidence.

A sample CV may teach hierarchy. An action-verb guide may improve vocabulary. A market guide may suggest a convention. None of those sources prove that a candidate performed a task, earned a qualification, achieved a metric or held a role.

Employer instructions and current verified requirements always outrank generic templates.

The structured reference modules and canonical binary source library are fully migrated and integrity-verified. See [Binary Reference Upload Status](reference_documents/UPLOAD_STATUS.md).

## Security and privacy

This repository is intentionally private.

Do not commit passwords, tokens, API keys, government identifiers or unnecessary sensitive personal information. Candidate-specific artifacts and source documents must not be published without an explicit privacy and rights review.

See [Security](SECURITY.md) and [Privacy](PRIVACY.md).

## Status

Career OS is an actively developed private system. Stable behavior belongs on `main`; material changes should be developed on focused branches and recorded in [CHANGELOG.md](CHANGELOG.md).

## Project principle

> A strong application is not a beautiful document produced quickly. It is a controlled chain from evidence to decision-ready proof.


## Execution layer

Career OS can now be driven through provider-independent commands:

```bash
python -m career_os new-application --id demo --job-title "Data Analyst" --employer "Example Org"
python -m career_os audit-cv --id demo --source candidate-cv.pdf
python -m career_os build-cv --id demo --source evidence.json --vacancy vacancy.json
python -m career_os build-cover-letter --id demo --source evidence.json --vacancy vacancy.json
python -m career_os run-ats --id demo --artifact final-cv.pdf --vacancy vacancy.json
python -m career_os render-qa --id demo --artifact final-cv.pdf
python -m career_os final-release --id demo
python -m career_os run-application --id demo --create-packet
```

See [Execution Layer](docs/EXECUTION-LAYER.md).

