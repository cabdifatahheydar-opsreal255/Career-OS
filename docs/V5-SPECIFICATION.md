# Career Application OS v5.0 — Product Specification

## Status

**ACTIVE — mainline v5 architecture**

## Why v5 exists

v4 established truth, evidence, fit, localization, ATS, human voice, red-team review, artifact QA and release control.

v5 adds a stronger **document-composition layer** learned from real application testing.

The key lesson:

> A truthful application can still fail if evidence selection, summary writing, chronology layout, cover-letter density, page balance, or cross-version preservation are weak.

v5 therefore treats the final application package as a controlled composition problem, not merely a writing problem.

---

# 1. Governing chain

**Truth → Evidence → Eligibility → Relevance → Positioning → Evidence Density → Human Voice → ATS → Composition → Render → Regression → Release → Submission → Learning**

New emphasis:
- evidence density;
- document composition;
- regression control;
- layout integrity;
- concise cover-letter architecture.

---

# 2. v5 principles

## 2.1 Specific evidence beats polished vagueness

Never replace:
- clinical/technical functions;
- methods;
- tools;
- target populations;
- documentation duties;
- referral duties;
- verified scope;

with smoother but weaker generic prose.

## 2.2 The newest version is not automatically the best

Every substantive new version must prove it is:
- at least as truthful;
- at least as relevant;
- at least as specific;
- no less complete on critical evidence.

## 2.3 ATS score is not job eligibility

Career OS may estimate ATS retrievability.

It must never imply:
- employer ATS certainty;
- selection probability;
- eligibility;

from keyword matching alone.

A 90+ internal ATS score may coexist with a blocking eligibility gap.

## 2.4 Page usage must be intentional

A one-page artifact should not:
- leave a giant dead lower region;
- compress everything into the top half;
- use filler to occupy space;
- shrink text to force fit.

Use evidence, spacing, hierarchy and composition intentionally.

## 2.5 CV and cover letter are different products

CV:
- evidence architecture;
- scanability;
- chronology;
- keyword discoverability;
- concise proof.

Cover letter:
- hook;
- strongest evidence;
- role/employer connection;
- contribution;
- concise close.

The cover letter is not a prose version of the CV.

---

# 3. New v5 subsystems

## A. Evidence Density Engine

Purpose:
choose the strongest evidence for limited document space.

Scores evidence by:
- requirement criticality;
- directness;
- verification status;
- specificity;
- differentiation;
- recency;
- document usefulness.

Output:
`evidence_density_map`

## B. Profile Composer

Purpose:
write a 40–65 word professional introduction.

Rules:
- identity first;
- 2–3 connected strengths;
- setting/context;
- no qualification inventory;
- no keyword dump;
- no empty praise.

## C. Chronology Presentation Engine

Purpose:
control how roles and dates appear visually.

Default:
- left-aligned chronology;
- role;
- employer + date on same left-aligned metadata line;
- one consistent date system;
- no floating right-side dates unless explicitly selected.

## D. Cover Letter Hook Engine

Purpose:
avoid generic "I am applying..." openings.

Hook formula:
**role need + candidate identity + strongest verified evidence/context**

## E. Cover Letter Compression Engine

Purpose:
keep letters persuasive without becoming CV-like.

Default:
- 4 core paragraphs;
- one page;
- roughly 250–400 words unless market/employer requires otherwise;
- remove repeated CV evidence;
- preserve 1–2 strongest examples.

## F. Page Utilization Engine

Purpose:
balance content across the page.

Checks:
- top/bottom balance;
- section density;
- white-space distribution;
- final-section integrity;
- readable body size;
- safe margins.

## G. ATS Evidence Mapping Engine

Purpose:
require important supported keywords to appear in context.

Preferred:
keyword in skills + proof in experience.

Avoid:
keyword-only skill walls.

## H. Cross-Version Regression Engine

Purpose:
compare Version N with Version N+1.

Detect:
- lost evidence;
- weakened specificity;
- changed dates;
- missing qualification year;
- unsupported metrics;
- changed employment type;
- design-driven content loss.

## I. Cross-Document Story Engine

Purpose:
ensure CV, cover letter, email, forms and statements use one master evidence model.

Rule:
omission may be acceptable;
contradiction is not.

## J. Artifact Visual QA Engine

Purpose:
inspect the actual rendered PDF, not just source text.

Checks:
- clipping;
- broken email/phone;
- wrapping;
- alignment;
- chronology;
- page balance;
- empty regions;
- overcrowding;
- final-section integrity.

---

# 4. Default one-page CV composition

1. Identity/contact line
2. Professional title
3. Professional Profile
4. Target Role Alignment or Core Competencies
5. Clinical / Professional Experience
6. Education
7. Training / Certifications / Digital Skills
8. Languages / Availability

Rules:
- no full justification;
- left alignment by default;
- no floating date column by default;
- body normally >=10 pt;
- dates stay attached to role/employer;
- contact line must remain readable;
- supporting information may be compressed before critical evidence.

---

# 5. Default cover-letter composition

1. Date
2. Employer / hiring team
3. Subject
4. Salutation
5. Hook
6. Strongest evidence paragraph
7. Supporting fit / employer connection
8. Contribution + closing
9. Candidate name
10. optional discreet footer contact

Default prohibition:
do not repeat the CV header as a large identity block unless specifically requested.

---

# 6. Professional summary standard

Default target:
- 40–65 words;
- 2–3 sentences;
- one paragraph.

Must answer:
- who is this person?
- what setting have they worked in?
- what 2–3 strengths matter for this vacancy?

Must not:
- list every course;
- list every acronym;
- repeat the skills section;
- invent objective language.

---

# 7. ATS policy

Career OS reports:

`ATS_RETRIEVABILITY_SCORE`

It does not report:
- guaranteed employer score;
- hiring probability;
- ranking certainty.

v5 ATS factors:
- critical-term coverage;
- term-in-context coverage;
- skill discoverability;
- role terminology;
- standard headings;
- chronology parseability;
- plain-text extraction;
- contact extraction;
- unsupported-keyword penalty.

Internal target:
- 90+ preferred for highly ATS-dependent applications;
- hard evidence integrity still outranks the score.

---

# 8. Release blockers added in v5

Block release if:
- profile is a keyword inventory;
- cover letter begins generically when a stronger evidence hook is available;
- CV loses critical evidence from a prior approved version;
- degree/completion date disappears unintentionally;
- contact data clips or wraps badly;
- chronology floats inconsistently;
- page has major dead space or over-compression;
- ATS terms appear without evidence;
- unsupported metric appears;
- CV and cover letter materially disagree;
- one-page constraint is met only by shrinking below safe readability.

---

# 9. Privacy rule

Career OS repository stores:
- generic logic;
- generic standards;
- sanitized examples;
- templates;
- test fixtures.

It must not store real candidate:
- names;
- phone numbers;
- emails;
- personal histories;
- application files;
- identifiers;

unless the user explicitly requests repository storage.

---

# 10. v5 lifecycle

INTAKE  
→ EVIDENCE_LOCK  
→ VACANCY_LOCK  
→ ELIGIBILITY_CHECK  
→ FIT_ANALYSIS  
→ POSITIONING  
→ EVIDENCE_DENSITY_MAP  
→ PROFILE_COMPOSED  
→ CV_COMPOSED  
→ COVER_LETTER_COMPOSED  
→ ATS_EVIDENCE_MAP  
→ HUMAN_VOICE  
→ REGRESSION_CHECK  
→ CROSS_DOCUMENT_CHECK  
→ RENDER  
→ VISUAL_QA  
→ SUCCESS_GATE  
→ FINAL_RELEASE  
→ USER_AUTHORIZED_SUBMISSION  
→ LEARNING

---

# 11. v5 success definition

A v5 application package is successful when it is:

- truthful;
- role-specific;
- evidence-dense;
- easy to scan;
- natural to read;
- ATS-retrievable;
- visually balanced;
- consistent across documents;
- defensible in interview;
- privacy-safe;
- free from silent regression.


---

# 12. Operational execution layer

Career OS v5.2 adds a provider-independent runtime under `career_os/`.

The runtime separates deterministic controls from AI judgment.

## Deterministic operations

- application-state creation;
- evidence/vacancy JSON ingestion;
- fit arithmetic;
- ATS term-retrievability scoring;
- protected-evidence/date regression comparison;
- DOCX→PDF rendering adapter;
- PDF render-QA asset generation;
- gate-state enforcement;
- next-action planning.

## AI-owned operations

- evidence verification;
- vacancy normalization;
- semantic match mapping;
- positioning;
- CV and cover-letter writing;
- Human Voice editing;
- semantic cross-document review;
- rendered visual judgment;
- positive success review.

## Execution principle

Generating an AI task packet does not complete the stage.

The owning specialist must produce the required result and the gate must be explicitly updated.

## Runtime privacy

The default runtime is `.career-os/`.

It is excluded from Git because it may contain candidate PII, vacancy snapshots, drafts and application artifacts.

## Planner

`python -m career_os run-application --id <id> --create-packet`

selects the next valid step without skipping unresolved gates.
