# Career OS Architecture

## Design goal

Career OS is a stateful multi-specialist application system, not a single writing prompt.

The architecture separates facts, interpretation, writing, validation, rendering, release, submission and learning so one stage cannot silently corrupt another.

## Three-layer model

### 1. Control layer

Owns:
- application state;
- stage activation;
- versions;
- handoffs;
- stale-state propagation;
- rollback;
- gate status;
- release flow.

Primary component: `skills/career-os/SKILL.md`.

### 2. Specialist layer

Sixteen focused specialists operate on explicit input/output contracts.

Some work can run in parallel after prerequisites are locked. Ownership boundaries remain fixed.

### 3. Knowledge layer

Contains:
- market rules;
- source corpus;
- CV design archetypes;
- professional writing standards;
- quality gates;
- templates;
- reference documents;
- source-freshness rules.

Knowledge informs decisions. It does not outrank employer instructions or verified current requirements.

## Core state objects

Career OS works with:

- Evidence Claim
- Candidate Profile
- Vacancy Snapshot
- Requirement Object
- Application Strategy
- Market Profile
- Resume Strategy
- Application Writing Packet
- ATS Report
- Human Voice Report
- Red-Team Report
- Correction Request
- Artifact QA Report
- Release Packet
- Submission Record
- Interview Learning Record

## Handoff Packet

Every specialist handoff should include:

- handoff_id
- application_id
- from_skill
- to_skill
- source_versions
- stage_completed
- gate_status
- outputs
- assumptions
- unresolved_issues
- locked_fields
- mutable_fields
- downstream_ready
- next_action

## Correction Request

A correction request contains:

- correction_id
- detected_by
- responsible_skill
- issue_type
- severity
- affected_artifacts
- affected_claims
- description
- evidence
- requested_action
- return_to
- blocks_pipeline
- status

## Minimal rollback

Corrections route to the earliest stage that caused the defect.

Examples:
- unsupported date → Evidence;
- chronology conflict → Candidate Profile;
- wrong vacancy requirement → Vacancy;
- weak relevance logic → Fit/Gap or Positioning;
- country-format problem → Market;
- resume structure problem → Resume;
- extraction failure → ATS or Artifact QA;
- generic writing → Human Voice;
- broken PDF → Artifact QA.

Only affected downstream outputs become stale.

## Safe parallelization

After Positioning and Market are locked, resume architecture and application-writing architecture may run in parallel.

Artifact QA cannot run before real rendered files exist.

Submission cannot run before Final Release.

## Release model

```text
Artifact QA PASS
      ↓
Positive Success Gate PASS
      ↓
Final Release Manager
      ↓
RELEASE_APPROVED
      ↓
Submission Manager
      ↓
Explicit user authorization
      ↓
External transaction
      ↓
SUBMITTED_FROZEN
```

Generated ≠ released.  
Released ≠ submitted.
