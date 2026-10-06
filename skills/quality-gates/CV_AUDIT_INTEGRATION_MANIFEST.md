# CV Audit Integration Manifest

## Purpose

This manifest prevents CV quality checks from becoming fragmented across isolated skills.

The shared source of truth is:

`Professional_CV_Design_Audit_Skill.md`

## Enforcement map

| Problem area | Primary owner | Verification owner |
|---|---|---|
| factual dates / evidence | Specialist 01 | Specialist 11 / 13 |
| chronology / overlaps / date precision | Specialist 02 | Specialist 11 / 13 |
| relevance / evidence priority | Specialist 04 / 05 | Specialist 11 |
| CV architecture / bullets / date system | Specialist 07 | Specialist 11 / 13 |
| ATS date parsing / reading order | Specialist 09 | Specialist 13 |
| AI-style noise / pacing | Specialist 10 | Specialist 11 |
| recruiter scan / credibility | Specialist 11 | Red-Team Gate |
| correction ownership / rollback | Specialist 12 | Orchestrator |
| alignment / spacing / fragmented dates / final section | Specialist 13 | Final Release |
| final release enforcement | Specialist 16 Final Release Manager | Blocks release unless both audit layers and Artifact QA pass |

## Non-negotiable future rule

No CV is considered finished because the text looks correct in the editor.

The final exported PDF/DOCX must independently pass:

- factual audit;
- date/chronology audit;
- writing/noise/pacing audit;
- ATS extraction audit;
- recruiter scan;
- alignment audit;
- spacing/typography audit;
- final-section audit;
- cross-document consistency.

Any re-render invalidates the previous render-level QA and requires a new artifact check.

# Second-Layer Success Gate Integration

The shared CV quality system now has two distinct layers:

## Layer 1 — Problem Audit

`Professional CV Design & Audit`

Purpose:
detect and correct defects.

## Layer 2 — Success Standard / Harvard-Level Final Quality Gate

Purpose:
prove that the finished professional CV + cover-letter package positively meets the target standard.

Layer 2 checks:

- identity clarity;
- tailoring;
- evidence priority;
- credibility;
- chronology;
- accomplishments;
- writing concision;
- human voice;
- scanability;
- ATS/human readability;
- differentiation;
- disciplined design;
- final export integrity;
- cover-letter specificity;
- `Why this role?`;
- `Why you?`;
- evidence-to-employer connection;
- cross-document factual consistency;
- interview defensibility.

Both layers are mandatory for ordinary professional resume/CV applications.

Specialist 16 must enforce this when built.


# Final Release Enforcement Implemented

Specialist 16 — Final Release Manager is now implemented.

For professional CV/resume applications, release requires:

1. Professional CV Design & Audit PASS
2. Date Integrity PASS
3. Noise & Pacing PASS
4. Recruiter / Red-Team PASS
5. Artifact QA PASS
6. Final-section integrity PASS
7. Harvard-Level Final Quality Gate PASS
8. Final Release PASS

The package cannot become `RELEASE_APPROVED` if any mandatory layer is missing, stale, blocked, or based on a different content/artifact version.