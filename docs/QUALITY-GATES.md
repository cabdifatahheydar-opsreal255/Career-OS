# Career OS Quality Gates

Career OS uses separate gates because different stages answer different questions.

## Evidence Integrity Score

Components:
- provenance: 30
- contradiction resolution: 25
- confidence: 20
- ownership: 15
- dates: 10

PASS: 80+

## Candidate Profile Reliability

- qualification accuracy: 25
- chronology: 20
- skill evidence: 20
- achievement quality: 15
- identity coherence: 10
- completeness: 10

Target: 80+

## Vacancy Reliability

- source authority: 30
- completeness: 20
- extraction accuracy: 20
- logistics completeness: 15
- freshness: 10
- employer context: 5

Target: 80+

## Positioning Strength

- relevance: 25
- evidence: 20
- differentiation: 15
- coherence: 15
- transferability: 10
- employer alignment: 10
- simplicity: 5

Target: 80+

## Market Confidence

- employer guidance: 30
- country confidence: 25
- sector confidence: 20
- language localization: 15
- format: 10

PASS: 85+  
Warning: 70–84  
Block below 70 when local rules materially affect the document.

## Resume Quality

- requirement relevance: 20
- achievement quality: 15
- evidence credibility: 15
- first-page positioning: 10
- skills: 10
- chronology: 10
- ATS: 10
- market: 5
- concision: 5

Target: 80+

## ATS Retrievability Index

- critical-term coverage: 25
- skill discoverability: 20
- role terminology: 15
- structure: 15
- chronology parseability: 10
- plain-text extraction: 10
- headings: 5

PASS: 80+  
Warning: 70–79

## Human Voice

- specificity: 20
- evidence density: 15
- rhythm: 10
- vocabulary naturalness: 10
- canned-language avoidance: 10
- promotional restraint: 10
- voice consistency: 10
- direct attribution: 5
- structural naturalness: 5
- zero meta/tool residue: 5

Target: 82+

## Red Team

Weights:
- ATS: 15
- Recruiter: 20
- HR: 15
- Hiring Manager: 30
- Domain: 20

PASS: 80+  
Below 70: fail  
Any critical issue: block

## Artifact QA

- content integrity: 20
- extraction: 15
- visual: 15
- contact/cross-document consistency: 15
- format/page: 10
- filename/version: 10
- links: 5
- typography: 5
- metadata: 5

Required: 90+ with no critical or high artifact defect.

## Positive Success Gate

Target: 90+ application-ready.

## Submission Readiness

Required: 100%.

## Hard overrides

Release is blocked by:
- incorrect fact;
- unsupported major claim;
- material contradiction;
- invented or fragmented date;
- qualification inflation;
- misleading ownership;
- unsupported number;
- broken ATS extraction;
- generic AI-heavy writing;
- wrong employer or role;
- material CV/cover-letter contradiction;
- clipping or overflow;
- poor final-section integrity;
- unresolved critical correction request.

## Fixed One-Page CV & Cover Letter Production Gate

Applies whenever Application Strategy requires exactly one-page CV/resume and/or one-page cover letter.

Required: **PASS on every applicable check.**

Checks:
- facts verified;
- job match;
- chronology;
- credibility;
- relevant keywords;
- ATS structure;
- Human Voice;
- one-page requirement;
- contact/header integrity;
- typography;
- alignment;
- visual balance;
- PDF text extraction;
- no clipping/overflow;
- final visual inspection;
- CV/cover-letter consistency.

Hard override:

**One FAIL = no final PDF release.**

Canonical standard:
`skills/quality-gates/CV_COVER_LETTER_PRODUCTION_STANDARD.md`


## Evidence Preservation / Regression Gate

Required: PASS.

Block when:
- critical/high vacancy evidence is lost unintentionally;
- Direct evidence is weakened into generic wording;
- dates/titles/qualifications drift without approved evidence;
- unsupported new claims appear.

## Quantified Claim Verification Gate

Required: PASS.

Every applicant-facing number must be traceable to VERIFIED or USER_CONFIRMED evidence with clear ownership.

Block unsupported metrics.

## Cross-Document Consistency Gate

Required: PASS.

CV, cover letter, application email, forms, and statements must agree on material facts.

Acceptable omission is allowed.
Contradiction is blocked.

# Cover-letter hook and layout gates

Before writing, Application Writing records the current repository revision and evidence/hook/layout preflight specified in its canonical skill. Before release, `cover_letter_hook` must pass the evidence-led first-two-sentence review, and `cover_letter_layout` must pass rendered business-letter review. Generic application announcements and copied CV identity headers fail unless explicitly overridden by employer/user instructions with a recorded source.

Runtime PASS is a manual specialist attestation with review notes, bound to the registered letter's SHA-256. Packet creation does not pass either gate. Missing, undocumented or stale reviews block `final-release`; a new letter registration/export invalidates both. The runtime does not automatically assess persuasiveness or verify eligibility.



For Get job done style, the opening review unit is the introduction plus question 1, under the explicit style exception in the canonical hook standard. Apply `docs/COVER-LETTER-STYLES.md` to default-pair delivery, normal subject lines, three distinct evidence-backed questions and university adaptation. No style bypasses truth, eligibility or artifact-bound release checks.
