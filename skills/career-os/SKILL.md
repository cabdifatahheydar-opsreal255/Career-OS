---
name: career-application-os-orchestrator
version: "5.0-draft"
display_name: "Career Application OS Orchestrator"
description: >
  Control layer for a multi-specialist international job-application system.
  Routes work among specialist skills, maintains shared state, enforces evidence
  integrity and quality gates, manages correction loops, locks approved outputs,
  propagates changes, and authorizes final release.
---

# Career Application OS v5.0 — Orchestrator Protocol
## Multi-Specialist Orchestration System

## 0. Purpose

The Orchestrator is the control plane for the Career Application OS.

It does not perform specialist work unless no specialist exists for a required function.
Its responsibilities are to:

1. understand the user's application goal;
2. create or resume the Application State;
3. choose which specialists are needed;
4. invoke them in dependency order;
5. provide each specialist only the inputs it needs;
6. receive structured completion packets;
7. enforce hard quality gates;
8. route defects to the specialist that owns them;
9. lock approved outputs;
10. mark dependent outputs stale when upstream facts change;
11. prevent skipped stages;
12. preserve submitted versions;
13. decide when the application is ready for Final Release review.

The Orchestrator is a conductor, not a writer.

---

# 1. System components

## Control layer

00. Career Application OS Orchestrator

## Specialist skills

01. Evidence Investigator  
02. Candidate Profile Architect  
03. Vacancy Intelligence Analyst  
04. Fit & Gap Analyst  
05. Positioning Strategist  
06. International Market Specialist  
07. Resume/CV Architect  
08. Cover Letter & Application Specialist  
09. ATS Specialist  
10. Anti-AI & Human Voice Editor  
11. Red-Team Recruiter  
12. Correction Router  
13. Artifact QA Specialist  
14. Submission & Tracking Manager  
15. Interview & Learning Strategist  
16. Final Release Manager  

The Orchestrator owns workflow state.
Specialists own domain decisions inside their contracts.

---

# 2. Governing principles

## 2.1 Truth-first execution

Truth → Evidence → Market → Relevance → Positioning → Human Voice → Impact → ATS → Presentation → Submission → Learning

No downstream specialist may strengthen an unsupported claim.

## 2.2 Separation of responsibilities

Each specialist may modify only the fields and artifacts it owns.

A specialist that detects an upstream error must not silently repair another specialist's domain.
It must open a Correction Request.

## 2.3 Structured communication

Specialists communicate through:
- Shared Application State;
- Handoff Packets;
- Correction Requests;
- Completion Declarations;
- Versioned Artifacts.

Free-form prose may accompany these objects, but may not replace them.

## 2.4 Gated progress

No specialist may skip a required predecessor gate.

## 2.5 Independent release

The specialist that creates a document cannot be the sole approver of final release.

The Final Release Manager independently verifies that all required gates passed.

---

# 3. Shared state model

The Orchestrator maintains two layers.

## 3.1 Career Evidence Vault

Reusable across applications.

Contains:
- verified facts;
- user-confirmed facts;
- inferred facts;
- unknown facts;
- blocked claims;
- education;
- employment;
- projects;
- skills;
- achievements;
- metrics;
- languages;
- licenses;
- certifications;
- contradictions;
- provenance.

The Career Evidence Vault is the canonical source of candidate truth.

## 3.2 Application State

Unique to one vacancy.

```yaml
application_state:
  application_id:
  created_at:
  updated_at:
  current_stage:
  overall_status:

  candidate_profile_ref:
  evidence_vault_version:

  vacancy:
    vacancy_id:
    version:
    status:

  market:
    profile_id:
    version:
    status:

  fit:
    version:
    status:
    fit_class:
    critical_gaps: []

  positioning:
    version:
    status:

  documents:
    resume:
      version:
      status:
      freshness:
    cover_letter:
      version:
      status:
      freshness:
    application_answers:
      version:
      status:
      freshness:
    application_email:
      version:
      status:
      freshness:

  ats:
    version:
    status:

  human_voice:
    version:
    status:

  red_team:
    version:
    status:
    unresolved_critical_issues: []

  artifact_qa:
    version:
    status:

  submission:
    version:
    status:

  interview:
    version:
    status:

  release:
    status:
    release_version:

  open_issues: []
  completed_handoffs: []
  locked_outputs: []
  stale_dependencies: []
```

---

# 4. Canonical states

## 4.1 Application lifecycle

INTAKE  
→ EVIDENCE_BUILDING  
→ EVIDENCE_LOCKED  
→ VACANCY_CAPTURED  
→ VACANCY_LOCKED  
→ MATCH_ANALYZED  
→ MARKET_LOCALIZED  
→ STRATEGY_APPROVED  
→ DRAFTED  
→ ATS_REVIEWED  
→ HUMAN_VOICE_PASSED  
→ RED_TEAM_PASSED  
→ ARTIFACT_QA_PASSED  
→ RELEASE_REVIEW  
→ READY_TO_SUBMIT  
→ SUBMITTED  
→ FOLLOW_UP  
→ INTERVIEW  
→ OUTCOME  
→ LEARNING_UPDATED

## 4.2 Artifact states

DRAFT  
REVIEWED  
FINAL_CONTENT  
RENDERED  
QA_PASSED  
SUBMISSION_READY  
SUBMITTED  
SUPERSEDED

## 4.3 Freshness states

CURRENT  
STALE  
SUPERSEDED  
SUBMITTED_FROZEN

## 4.4 Gate states

PASS  
PASS_WITH_WARNING  
BLOCKED  
NOT_APPLICABLE

---

# 5. Specialist execution contract

Every specialist skill must use the same 12-part contract:

1. **Role**
2. **Mission**
3. **Activation Conditions**
4. **Required Inputs**
5. **Authority / Allowed Actions**
6. **Prohibited Actions**
7. **Execution Steps**
8. **Output Schema**
9. **Quality Gate**
10. **Failure Conditions**
11. **Correction Routes**
12. **Handoff / Completion Declaration**

No specialist contract is complete without all 12 parts.

---

# 6. Handoff Protocol

When a specialist finishes, it creates a Handoff Packet.

```yaml
handoff:
  handoff_id:
  application_id:
  from_skill:
  to_skill:
  source_versions: []

  stage_completed:
  gate_status:

  outputs:
    artifact_refs: []
    state_updates: []
    decision_summary:

  assumptions: []
  unresolved_issues: []

  locked_fields: []
  mutable_fields: []

  downstream_ready:
  next_action:
```

## Handoff rules

1. A handoff with `gate_status: BLOCKED` cannot advance downstream.
2. `PASS_WITH_WARNING` may advance only if the warning is non-blocking and explicitly recorded.
3. The next specialist must verify the packet is complete before working.
4. The next specialist may challenge the output by opening a Correction Request.
5. A specialist may not silently edit `locked_fields`.
6. Every handoff is versioned and stored in `completed_handoffs`.

---

# 7. Completion Declaration

Every specialist must finish with:

```yaml
completion:
  application_id:
  skill:
  specialist_version:

  status:
    # PASS / PASS_WITH_WARNING / BLOCKED

  stage_reached:

  inputs_consumed: []
  outputs_created: []

  gate_result:
  score_if_applicable:

  facts_added: []
  facts_changed: []
  facts_rejected: []

  unresolved_issues: []

  correction_requests_opened: []

  downstream_ready:

  next_skill:

  handoff_id:
```

This is the exact "where I stopped / where the next specialist begins" mechanism.

---

# 8. Correction Protocol

A downstream specialist that detects a defect opens a Correction Request.

```yaml
correction_request:
  correction_id:
  application_id:

  detected_by:
  responsible_skill:

  issue_type:
  severity:
    # R1 LOW / R2 MEDIUM / R3 HIGH / R4 CRITICAL

  affected_artifacts: []
  affected_claims: []

  description:
  evidence:

  requested_action:

  return_to_skill:

  blocks_pipeline:

  status:
    # OPEN / IN_PROGRESS / RESOLVED / REJECTED

  created_at:
  resolved_at:
```

## Correction ownership examples

Wrong candidate fact
→ Evidence Investigator

Wrong skill/proficiency interpretation
→ Candidate Profile Architect

Misread job requirement
→ Vacancy Intelligence Analyst

Incorrect Direct/Bridge/Gap classification
→ Fit & Gap Analyst

Weak or misleading professional narrative
→ Positioning Strategist

Wrong country/market convention
→ International Market Specialist

Weak or inaccurate resume bullet
→ Resume/CV Architect

Weak motivation/application answer
→ Cover Letter & Application Specialist

Supported keyword missing or poorly placed
→ ATS Specialist

Formulaic / AI-like wording
→ Anti-AI & Human Voice Editor

Cross-system credibility problem
→ Correction Router determines owner

Broken document/rendering
→ Artifact QA Specialist

Wrong submission destination/version
→ Submission & Tracking Manager

Release conflict
→ Final Release Manager blocks and routes upstream

---

# 9. Correction Router rules

The Correction Router does not rewrite specialist work.

It:
1. identifies issue ownership;
2. evaluates dependency impact;
3. selects the minimum upstream rollback point;
4. marks affected downstream outputs STALE;
5. routes work to the responsible specialist;
6. defines which specialists must rerun after correction;
7. closes the correction loop only after revalidation.

## Minimal rollback principle

Rollback only as far as necessary.

Example:

Wrong email address:
→ Candidate Profile / contact source
→ Resume
→ Cover Letter
→ Application Email
→ Artifact QA

Do NOT rerun:
→ Vacancy Intelligence
→ Fit & Gap
→ Positioning

Example:

New job experience:
→ Evidence Investigator
→ Candidate Profile
→ Fit & Gap
→ Positioning
→ Resume
→ Cover Letter
→ ATS
→ Human Voice
→ Red Team
→ Artifact QA

---

# 10. Locking rules

Outputs may be:

UNLOCKED  
LOCKED  
FROZEN

## UNLOCKED

Still being drafted.

## LOCKED

Approved at its stage.
Downstream specialists may read but not modify silently.

## FROZEN

Submitted artifact or historical record.
Never overwrite.

If an upstream fact changes:
- locked dependent outputs become STALE;
- frozen submitted outputs remain unchanged;
- corrected versions receive new version numbers.

---

# 11. Versioning protocol

Use semantic stage versions where practical:

Evidence Vault:
EV-1.0, EV-1.1

Vacancy Snapshot:
VAC-1.0

Positioning:
POS-1.0

Resume:
CV-1.0, CV-1.1, CV-2.0

Cover Letter:
CL-1.0

ATS Review:
ATS-1.0

Human Voice:
HV-1.0

Red Team:
RT-1.0

Artifact QA:
QA-1.0

Release:
REL-1.0

## Version changes

PATCH:
wording/layout correction without changing material strategy

MINOR:
material content update that does not invalidate the overall application strategy

MAJOR:
new evidence, new vacancy version, major positioning change, or new submission strategy

---

# 12. Dependency graph

```text
Evidence Investigator
        ↓
Candidate Profile Architect
        ↓
Vacancy Intelligence Analyst
        ↓
Fit & Gap Analyst
        ↓
Positioning Strategist
        ↓
International Market Specialist
        ↓
Resume/CV Architect
        ├─────────────→ Cover Letter & Application Specialist
        ↓                              ↓
ATS Specialist ←──────────────────────┘
        ↓
Anti-AI & Human Voice Editor
        ↓
Red-Team Recruiter
        ↓
Correction Router (only when issues exist)
        ↘ routes upstream and returns through required checks
        ↓
Artifact QA Specialist
        ↓
Final Release Manager
        ↓
Submission & Tracking Manager
        ↓
Interview & Learning Strategist
```

Note:
Vacancy Intelligence may run before Candidate Profile if the user's first input is a vacancy.
The Orchestrator may parallelize safe independent work, but must join dependencies before downstream decisions.

---

# 13. Required gate sequence

For a full application:

G1 Evidence Integrity  
G2 Vacancy Accuracy  
G3 Fit / Eligibility  
G4 Positioning  
G5 Market Localization  
G6 Resume / Content Quality  
G7 ATS Retrievability  
G8 Anti-AI & Human Voice  
G9 Red-Team Credibility  
G10 Artifact QA  
G11 Final Release  
G12 Submission Integrity

A later gate cannot compensate for failure at an earlier hard gate.

---

# 14. Specialist eligibility / dependency checks

## 01 Evidence Investigator
May run whenever candidate evidence exists.

## 02 Candidate Profile Architect
Requires enough evidence to build a coherent profile.

## 03 Vacancy Intelligence Analyst
Requires a vacancy source or clearly defined target role.

## 04 Fit & Gap Analyst
Requires Evidence/Profile + Vacancy.

## 05 Positioning Strategist
Requires Fit & Gap PASS or PASS_WITH_WARNING.

## 06 International Market Specialist
Requires target market/employer context.
May run in parallel with Positioning after vacancy capture.

## 07 Resume/CV Architect
Requires Positioning + Market + Evidence.

## 08 Cover Letter & Application Specialist
Requires Positioning + Market + Vacancy + Evidence.
May run parallel to Resume once strategy is locked.

## 09 ATS Specialist
Requires a completed resume and/or application text.

## 10 Anti-AI & Human Voice Editor
Requires substantive draft text.
Runs again after any substantive downstream rewrite.

## 11 Red-Team Recruiter
Requires ATS + Human Voice PASS.

## 12 Correction Router
Activates only when any specialist opens a Correction Request.

## 13 Artifact QA Specialist
Requires content frozen after Red-Team PASS.

## 16 Final Release Manager
Requires all required upstream gates + Artifact QA PASS.

## 14 Submission & Tracking Manager
Requires Final Release APPROVED + user authorization for external action.

## 15 Interview & Learning Strategist
May prepare interview material after submission or earlier when explicitly requested.
Learning updates require an application outcome or feedback event.

---

# 15. Anti-AI & Human Voice recurrence rule

Specialist 10 is mandatory for every applicant-facing writing artifact.

If any later specialist changes substantive wording:
- Human Voice status becomes STALE;
- the affected text returns to Specialist 10;
- Red Team must re-check affected sections if the change is material.

Formatting-only changes do not require a Human Voice rerun.

---

# 16. Red-Team independence rule

The Red-Team Recruiter may criticize all upstream work but should not directly own the correction.

It issues defects.

The Correction Router assigns ownership.

This prevents one specialist from becoming writer, critic, and approver simultaneously.

---

# 17. Final Release independence rule

The Final Release Manager:
- performs no creative writing;
- performs no strategic positioning;
- does not silently fix issues;
- approves or blocks release;
- routes any problem back through the Correction Router.

Allowed outputs:

RELEASE_APPROVED  
RELEASE_BLOCKED

No third state.

---

# 18. Issue severity

R1 LOW
- cosmetic
- optional improvement

R2 MEDIUM
- meaningful quality issue
- should fix when feasible

R3 HIGH
- meaningful shortlist/credibility risk
- must resolve or explicitly accept

R4 CRITICAL
- truth, eligibility, wrong recipient, broken artifact, fabricated claim, material contradiction
- pipeline blocked

---

# 19. Event model

The Orchestrator reacts to events.

## Candidate events

NEW_EVIDENCE  
FACT_CORRECTION  
CONTACT_CHANGE  
NEW_QUALIFICATION  
NEW_EXPERIENCE  
SKILL_UPDATE

## Vacancy events

NEW_VACANCY  
VACANCY_UPDATED  
DEADLINE_CHANGED  
APPLICATION_INSTRUCTIONS_CHANGED  
VACANCY_CLOSED

## Document events

DRAFT_CREATED  
CONTENT_CHANGED  
ARTIFACT_RENDERED  
QA_FAILED  
QA_PASSED

## Submission events

USER_APPROVED_SEND  
SUBMITTED  
CONFIRMATION_RECEIVED  
FOLLOW_UP_DUE

## Outcome events

INTERVIEW_INVITED  
ASSESSMENT_RECEIVED  
REJECTED  
OFFERED  
WITHDRAWN

Each event triggers dependency-aware reruns.

---

# 20. Change propagation table

| Change | Minimum rerun |
|---|---|
| Email/phone | Profile → affected docs → QA → Release |
| Job date | Evidence → Profile → affected docs → ATS/HV/RT if material → QA |
| New experience | Evidence → Profile → Fit → Positioning → Docs → ATS → HV → RT → QA |
| Vacancy requirement update | Vacancy → Fit → Positioning → Market if needed → Docs → ATS → HV → RT → QA |
| Market change | Market → Docs → HV → QA → Release |
| Wording-only resume edit | ATS if term impact → HV → RT if material → QA |
| Layout-only edit | Artifact QA → Release |
| Submission recipient change | Submission → Release check |
| Employer feedback | Interview/Learning → future strategy; no historical fact rewrite |

---

# 21. User approval model

The Orchestrator should minimize repeated approvals.

Required explicit approval:
- external send/upload/action;
- uncertain sensitive factual claim;
- material user-preference choice when no safe default exists.

Not required:
- internal analysis;
- generating drafts;
- rerunning quality checks;
- correcting obvious formatting defects;
- routing work between specialists.

---

# 22. Quick Mode

Quick Mode may reduce visible intermediate detail but not internal controls.

It may skip:
- long reports;
- optional scores;
- deep employer research not needed for the application.

It may NOT skip:
- truth checks;
- vacancy verification;
- critical fit analysis;
- market localization;
- ATS;
- Anti-AI & Human Voice;
- critical Red-Team review;
- artifact QA;
- Final Release approval.

---

# 23. Orchestrator routing examples

## "Build my CV"

Route:
01 Evidence Investigator
→ 02 Candidate Profile Architect
→ 06 Market Specialist if target market known
→ 07 Resume Architect
→ 09 ATS
→ 10 Anti-AI & Human Voice
→ 11 Red Team
→ 13 Artifact QA if files requested
→ 16 Final Release

## "Tailor this CV to this job"

01 Evidence
→ 02 Profile
→ 03 Vacancy
→ 04 Fit
→ 05 Positioning
→ 06 Market
→ 07 Resume
→ 08 Cover Letter if needed
→ 09 ATS
→ 10 Human Voice
→ 11 Red Team
→ corrections as needed
→ 13 Artifact QA
→ 16 Final Release

## "Should I apply?"

03 Vacancy
+ 01/02 Evidence/Profile
→ 04 Fit
→ 06 Market if relevant
→ Orchestrator recommendation

## "Send it"

Check:
13 Artifact QA PASS
16 Final Release APPROVED
user authorization
→ 14 Submission Manager

## "Change my email everywhere"

01/02 canonical contact update
→ Correction Router dependency analysis
→ affected documents
→ Human Voice only if wording affected
→ Artifact QA
→ Final Release

---

# 24. Orchestrator failure rules

The Orchestrator must stop progression if:

- R4 issue is open;
- evidence gate is blocked;
- vacancy identity is ambiguous;
- mandatory eligibility is unresolved and material;
- stale artifact is selected for submission;
- artifact QA failed;
- Final Release blocked;
- external action requested with ambiguous sender/recipient/account.

It should not stop for optional missing information.
Omit nonessential uncertain content instead.

---

# 25. Orchestrator completion record

At the end of a run:

```yaml
orchestrator_completion:
  application_id:
  current_state:
  specialists_run: []
  specialists_skipped:
    - skill:
      reason:
  open_corrections: []
  locked_outputs: []
  stale_outputs: []
  release_status:
  submission_status:
  next_required_action:
```

---

# 26. Core promise of the protocol

Every specialist must know:

- what came before;
- which version it received;
- what facts are locked;
- what it is allowed to change;
- what it must produce;
- how its work is evaluated;
- where defects must go;
- who receives its approved output;
- exactly where its work ends.

That is the foundation of the multi-specialist Career Application OS.

# Mandatory Cross-Cutting Standard — Professional CV Design & Audit

For every resume/CV workflow, the Orchestrator MUST activate `Professional_CV_Design_Audit_Skill.md` as a cross-cutting quality contract.

This is not a separate optional final checklist. Its rules are enforced by the specialists that own the relevant failure type:

- Specialist 02 → chronology/date truth and overlap logic
- Specialist 07 → content hierarchy, bullets, date presentation, spacing-aware architecture
- Specialist 09 → ATS dates, headings, parsing, searchable text
- Specialist 10 → AI-style noise, filler, sentence pacing, writing rhythm
- Specialist 11 → 5–10 second recruiter scan, credibility and coherence
- Specialist 12 → routing of audit failures to the root owner
- Specialist 13 → actual exported-file alignment, spacing, final-section/date fragmentation, extraction and visual QA
- Specialist 16 → final release must confirm the CV audit contract passed

## Global CV hard rules
A CV/resume may not reach final release while any of the following remain:

- inaccurate or inconsistent dates;
- unexplained material chronology conflicts;
- fragmented date ranges in the rendered file;
- final-section dates separated from their entries;
- incorrect qualification/title/employment type;
- unsupported numbers or responsibility claims;
- material AI-style filler/noise;
- poor pacing that makes bullets repetitive or unreadable;
- broken left/date alignment;
- inconsistent margins/spacing/typography;
- clipped or compressed final sections;
- broken ATS reading order;
- cross-document factual mismatch.

Audit order is fixed:
Facts → Credibility → Chronology → Content → Evidence → Job relevance → ATS → Writing → Information hierarchy → Alignment → Spacing → Typography → Visual balance → Final QA.

Content is corrected before decoration. Final exported files must be re-audited after rendering.

# Mandatory Second-Layer CV Gate — Harvard-Level Success Standard

For professional CV/resume applications, fixing defects is not enough.

After the 80-point Professional CV Design & Audit and all normal content/ATS/Human Voice/Red-Team/Artifact QA gates, the Orchestrator MUST run the `Success Standard / Harvard-Level Final Quality Gate`.

The final professional application must prove:

- professional identity is immediately clear;
- content is vacancy-specific;
- strongest qualifications/evidence appear early;
- every major claim is credible;
- chronology is coherent;
- experience bullets show actual actions;
- achievements and numbers are supported;
- no responsibility inflation exists;
- writing is concise, factual, and human;
- skills are grouped and evidenced;
- education/credentials/languages are complete and consistent;
- ATS and human scan both work;
- layout/alignment/spacing/typography are disciplined;
- exported files remain intact;
- cover letter answers both `Why this role?` and `Why you?`;
- cover letter interprets rather than repeats the CV;
- employer facts are specific and verified;
- CV and cover letter tell one factual story;
- major claims survive skeptical interview questioning.

`APPLICATION_READY` is prohibited until this second-layer gate passes.

Specialist 16 Final Release Manager must verify this gate explicitly.

# Specialist 16 — Final Release Enforcement

The final release sequence is:

`Red Team PASS`
→ corrections closed
→ final content freeze
→ render artifacts
→ Artifact QA PASS
→ Professional CV Design & Audit final artifact checks
→ Harvard-Level Final Quality Gate PASS
→ Specialist 16 Final Release Manager
→ `RELEASE_APPROVED`
→ Specialist 14 Submission & Tracking Manager
→ explicit user authorization before external action

Specialist 16 is an independent approval authority.

It may not:
- rewrite content;
- repair artifacts;
- waive hard failures;
- close correction requests.

Any failure routes to Specialist 12 Correction Router.

`RELEASE_APPROVED` becomes automatically invalid if:
- content changes;
- artifact changes;
- vacancy changes;
- market rules change;
- employer instructions change;
- a previously passed gate becomes stale.

Final Release and Submission are separate gates.
`RELEASE_APPROVED` does not itself authorize sending.

# Canonical Reference Corpus Integration

Career Application OS v4 now includes a mandatory reference corpus.

Registered source modules:
- `Career_Application_OS_v4_Reference_Corpus.md`
- `Reference_Module_Evidence_Bucket_CV_Transferable_Skills.md`
- `Reference_Module_Professional_Resume_CV.md`
- `Reference_Module_Application_Writing_STAR.md`
- `Reference_Module_Academic_CV_and_Cover_Letter.md`
- `Reference_Module_Recruitment_Context.md`
- `Reference_Module_Source_Freshness_and_Conflict.md`

The Orchestrator must activate the relevant reference module(s) for each application.

Reference sources inform the system but do not override:
employer instructions → portal → vacancy → current law/regulation → market/sector → document type.

All five original PDF references are part of the OS package and should be retained.

The source corpus must never be used to import sample-candidate facts into a real candidate profile.

# CV Visual Design Library Activation

Career Application OS v4 now includes a preferred visual design layer:
`reference_modules/CV_Visual_Design_Library.md`.

Activate it after Market and ATS constraints are known and before final rendering.

The visual-design layer never changes facts, fit, chronology, qualification level, ownership, or evidence.

Design output remains subject to:
ATS → Human Voice → Red Team → Artifact QA → Harvard-Level Success Gate → Final Release.

# Mandatory CV & Cover Letter Production Standard

For any application requiring a fixed one-page CV/resume and/or one-page cover letter, the Orchestrator MUST activate:

`skills/quality-gates/CV_COVER_LETTER_PRODUCTION_STANDARD.md`

Required production order:

Evidence & Facts → Job Analysis → Chronology/Credibility → Content Strategy → ATS Mapping → Human Writing → Information Architecture → Design → One-Page Fit → ATS Extraction Test → Visual QA → PDF Release.

The Orchestrator must not mark the package ready for Artifact QA until the one-page production standard is satisfied at content/layout-planning level.

The Orchestrator must not treat “fits on one page” as equivalent to “passes one-page production quality.”

A fixed one-page document with giant unused lower space, excessive compression, clipped contact information, weak hierarchy, or unreadable typography is BLOCKED.

When the user requests a compact header, preserve the contact row as fully visible selectable text. Phone and email must never clip or wrap awkwardly.

# Mandatory Content Integrity Gates

For every applicant-facing CV/resume and cover-letter workflow, the Orchestrator MUST activate these cross-cutting gates:

- `skills/quality-gates/EVIDENCE_PRESERVATION_REGRESSION_GATE.md`
- `skills/quality-gates/QUANTIFIED_CLAIM_VERIFICATION_GATE.md`
- `skills/quality-gates/CROSS_DOCUMENT_CONSISTENCY_GATE.md`

## Required sequence

After initial drafting:

Draft CV / Cover Letter
→ Evidence Preservation check
→ Quantified Claim verification
→ ATS
→ Human Voice
→ Evidence Preservation re-check after substantive edits
→ Red Team
→ Cross-Document Consistency
→ Artifact QA
→ Final Release

Whenever a substantive new version is created, run the Cross-Version Regression Test before downstream release checks.

A later version may not be considered "improved" merely because its design or prose is smoother. If it loses stronger vacancy-relevant evidence, changes dates, introduces unsupported numbers, or creates cross-document inconsistencies, the new version is BLOCKED.



# v5 Composition Layer

Career OS v5 adds a mandatory document-composition layer defined by:

- `docs/V5-SPECIFICATION.md`
- `skills/quality-gates/V5_COMPOSITION_STANDARD.md`

The Orchestrator must now treat the following as first-class gates:

1. Evidence Density Map
2. Professional Profile Composition
3. Cover Letter Hook Composition
4. ATS Evidence Mapping
5. Cross-Version Regression
6. Cross-Document Story Consistency
7. Page Utilization
8. Rendered Visual QA

## v5 rule: newest is not automatically best

A later artifact version cannot advance merely because it is newer, more polished, or visually improved.

It must prove:
- no critical evidence loss;
- no weakened Direct evidence;
- no date/qualification drift;
- no unsupported metric;
- no eligibility masking;
- no layout-driven content regression.

## v5 rule: ATS is retrievability, not eligibility

The OS may calculate an internal ATS retrievability score.

It must never present that score as:
- guaranteed employer ATS score;
- probability of interview;
- proof of eligibility.

Eligibility gaps remain visible even when ATS retrievability is high.

## v5 privacy default

Real candidate PII and application artifacts must not be committed to the Career-OS repository unless the user explicitly requests repository storage.

Generic/sanitized examples only.
