# Career OS — Cover Letter Opening / Hook Standard

## Status

**MANDATORY** for cover letters. Exceptions require an explicit employer instruction or explicit user override recorded with its source and affected rule. General market/formality preferences are not exceptions.

## Purpose

The opening of a cover letter must earn attention by showing an immediate, truthful connection between the candidate and the role.

Career OS must not default to generic openings such as:

- "I am applying for..."
- "I am writing to apply for..."
- "Please accept my application for..."
- "I am excited to apply for..."

These phrases may appear later if needed for clarity; they fail the opening check without a documented explicit exception. Equivalent generic application announcements also fail, even when worded differently.

---

# 1. Hook formula

The preferred opening should combine:

**Role need + candidate identity + strongest verified evidence/context**

Typical patterns:

### Evidence-first
`[Relevant work/context] has given me practical experience that closely matches [employer/role need]. As a [professional identity], I have worked across [2–4 connected high-priority functions].`

### Role-connection
`[Employer's need] closely reflects the work I have already been doing as a [professional identity], particularly across [high-priority functions/context].`

### Context-first
`My strongest experience has been where [two relevant domains/settings] meet: [brief evidence]. That background has given me practical experience in [high-priority functions].`

---

# 2. Hook requirements

The first 1–2 sentences MUST:

- be specific to the vacancy;
- use only VERIFIED or USER_CONFIRMED evidence;
- show the candidate's professional identity;
- surface the strongest relevant Direct evidence available (or accurately describe relevant transferable evidence when no Direct evidence exists);
- avoid empty praise;
- avoid exaggerated claims;
- avoid repeating the job title as the only content;
- be difficult to paste unchanged into unrelated applications.

---

# 3. Evidence hierarchy

Prefer opening evidence in this order:

1. direct experience matching critical requirements;
2. relevant working environment/population;
3. distinctive verified achievement or scope;
4. directly relevant qualification;
5. motivation only after evidence.

Do not open with education dates or a long qualification inventory unless eligibility makes that essential.

---

# 4. Anti-generic rule

If the opening could fit hundreds of unrelated applicants, rewrite it.

Weak:
> I am applying for the Qualified Nurse position at Example Organisation.

Stronger:
> Supporting women through antenatal care, delivery and postnatal recovery has given me practical maternal-care experience relevant to Example Organisation's mobile health programme.

This is a fictional illustration, not candidate evidence. Never import its duties into an application. A midwifery graduate must not be relabelled a qualified nurse without verified authority; relevance to maternal care does not establish every nursing-role requirement. Do not add outreach, nutrition or independent clinical duties merely because the vacancy mentions them.

---

# 5. Motivation rule

Do not invent enthusiasm.

Avoid unsupported:
- "I have always dreamed of working for..."
- "I am deeply passionate about..."
- "Your organization has always inspired me..."

Use employer-specific motivation only when it is grounded in:
- the vacancy;
- the organization's verified work;
- the candidate's real interests or experience.

---

# 6. Cover letter architecture after the hook

After the opening:

1. **Hook / role connection**
2. **Strongest evidence**
3. **Why this employer / context**
4. **Contribution + closing**

Do not turn the letter into a prose copy of the CV.

---

# 7. Release check

Before composition, record: repository revision, vacancy need/source, accurate identity, strongest claim IDs with VERIFIED/USER_CONFIRMED status, unresolved eligibility gaps, proposed first two sentences and any explicit exception. Missing evidence blocks release, not the creation of a labelled internal draft.

Reviewer must inspect the actual first two sentences, trace factual claims to the locked evidence, and record the result and reason. An adjective such as "qualified" or "experienced" is not proof. No guarantee of impressing a reader or receiving an interview is permitted.

PASS when:
- opening is role-specific;
- candidate identity is clear;
- strongest evidence appears early;
- no generic "I am applying..." default;
- no unsupported adjective or motivation;
- the opening reads naturally aloud;
- it does not duplicate the entire CV profile.

BLOCK when:
- opening is generic;
- evidence is vague;
- applicant status is inflated;
- motivation is fabricated;
- the hook introduces unsupported metrics or responsibilities.

Runtime gate: `cover_letter_hook`. PASS requires a substantive specialist review note and the current artifact fingerprint; a task packet or keyword match alone is never PASS. Review again after any letter edit or export.


# Two cover-letter styles — standing user preference (2026-10-20)

For every cover-letter or university motivation-letter request, produce TWO complete, separately labelled letters for the same vacancy and candidate:
1. **Style 1 — Evidence-led professional** (`evidence_led`): preserve the existing evidence-first opening and concise professional narrative.
2. **Style 2 — Get job done style** (`get_job_done`, legacy alias `direct_questions`): use the question-led architecture below.

Do not ask the user to choose a style before producing the pair. Provide a brief recommendation after both letters, grounded in the employer's stated requirements and the actual writing, without promising hiring results. The user chooses the version to use. A later explicit request for only one style overrides the pair for that request. Employer prohibitions or mandatory formats still control submission; label any incompatible alternative as an internal draft and explain why.

## Style 2 architecture

- Subject: "Application for [Job Title] at [Organization]" (French: "Candidature au poste de [intitulé] – [organisation]"). For university admissions use "Candidature au [programme] – [université]". Never prefix "Different Application", "Candidature différente", or the internal style name unless explicitly requested. An employer/university-required subject/reference takes precedence.
- Appropriate salutation; never invent a hiring-manager name.
- Short confident introduction inviting direct questions: e.g. "For your [role/team] vacancy, I have three direct questions for your hiring team."
- Exactly THREE numbered questions, using "Would you be interested in hiring..." / "Would you be interested in bringing in..." or a natural localized equivalent such as "Seriez-vous intéressé(e) par un profil qui... ?"
  1. Connect the highest-priority role need to concrete verified candidate work.
  2. Connect a second role need to verified tools, methods or practical experience.
  3. Connect a distinct evidenced contribution to the team's needs.
- One short paragraph connecting the candidate's actual background to the employer's specific work and realistic contribution.
- Conditional interview invitation: "If you answered yes to these questions, I would welcome an interview to discuss how I can contribute to [Company]." Mention a portfolio only when one exists and is suitable to share; do not invent availability.
- Signoff, name, phone and email in the signature, using confirmed details.

Preserve the user's confident question format, not the sample engineer's facts. Never import circuits, embedded systems, microcontrollers or other sample skills into another candidate's letter. Questions imply factual claims and require the same claim IDs and evidence checks as declarative sentences. "Zero margin for error", "consistently delivers top technical output", and "elevates standards" cannot be copied without specific supporting evidence; prefer concrete work and outcomes. Do not make unsupported generalizations about other applicants or claim "I do not send standard templates"; use the direct invitation above.

## Explicit scope of the style exception

Source: user's request on 2026-10-20 to receive both styles every time, followed by their three-question cover-letter example.
For `get_job_done` (including legacy alias `direct_questions`) only, the short introduction plus first numbered question is the opening review unit. This explicitly overrides the first-two-sentences evidence placement and the ordinary paragraph-only architecture in the application-writing skill, v5 composition defaults and related production checks. Candidate identity and strongest relevant evidence must appear in that opening unit. The numbered questions supply the evidence block; the contribution paragraph supplies employer/role connection; the interview invitation supplies the close. Do not fail or rewrite this style into Style 1 solely because it uses questions or a short introductory sentence.
All truth, eligibility, business-letter layout, word limits, evidence integrity and artifact review requirements remain mandatory. Style 1 retains its existing opening rules.

## Pair delivery and review

Use one locked candidate evidence base and vacancy snapshot for both versions. Keep qualifications, dates, identity, metrics, gaps and contact values consistent. Match the job's application language unless the user requests otherwise. No placeholders in released letters. If evidence is insufficient for three distinct supported questions, return clearly labelled incomplete drafts and identify the missing evidence; never fill the gap with invented claims.

Deliver two full letters, not two openings or a merged hybrid. Keep version labels and the choice recommendation outside the employer-facing text. When files are requested, export distinct `cover_letter_style_1` and `cover_letter_style_2` files and review each exported artifact separately. Record style ID, claim mapping, hook/layout reviews and any exception for each variant; one variant's PASS does not approve the other.

The existing runtime has a single `artifacts.cover_letter` slot. Keep unselected alternatives as private draft outputs, never overwrite one with the other, and register only the chosen letter in that slot for final release. A paired writing output does not imply a new multi-artifact runtime API or authorize submission.

## Regression acceptance scenarios

- Ordinary cover-letter request: two complete letters, same candidate/job, distinct structures, short choice recommendation.
- Style 1: existing evidence-led hook and business-letter layout preserved.
- Style 2: exactly three numbered questions, supported and vacancy-specific, contribution paragraph, conditional interview invitation and signature.
- Non-engineering candidate: no technical claims inherited from the example.
- Unsupported absolute/performance claim: omit or replace with evidenced work; fail release if retained unsupported.
- French vacancy: both letters in French; natural question phrasing.
- Mandatory employer subject/format: comply; any incompatible alternative clearly marked internal.
- Explicit single-style request: return only that style.
- Missing evidence: incomplete draft status, no fabricated third capability or qualification.
- Edit/export: refresh the affected variant's reviews; no reuse of another variant's PASS.


## French Style 2 reference — user example supplied 2026-10-20

Use this French structure when the application language is French. This is a style template, not candidate evidence. Replace every bracketed field from locked sources before release. Retain exactly three direct questions and the confident, courteous tone.

> Objet : Candidature au poste de [intitulé du poste] – [organisation]
>
> Madame, Monsieur,
>
> Pour votre poste de [intitulé du poste], j’ai trois questions directes à votre équipe de recrutement :
>
> 1. Seriez-vous intéressé(e) par l’embauche d’un [identité professionnelle exacte] qui [activité ou réalisation vérifiée répondant au besoin principal du poste] ?
> 2. Seriez-vous intéressé(e) par l’embauche d’un candidat ayant une expérience pratique de [outils, méthodes ou missions vérifiés utiles au poste] ?
> 3. Seriez-vous intéressé(e) par l’intégration d’un [identité professionnelle exacte] qui [autre contribution concrète étayée par son expérience] ?
>
> Mon parcours est centré sur [domaines réellement pratiqués]. Dans ce poste, je pourrai mettre cette expérience au service de [Nom de l’entreprise] et contribuer à [mission, équipe ou projet confirmé dans l’offre ou par une source vérifiée].
>
> Si vous avez répondu oui à ces questions, je vous propose un entretien pour échanger sur mon expérience et discuter de ma contribution à [Nom de l’entreprise].
>
> Cordialement,
>
> [Votre nom]
>
> [Votre numéro de téléphone]
>
> [Votre adresse e-mail]

Resolve gender and number naturally in the final letter, without guessing the recipient's identity. Use "Madame, Monsieur" when the recipient is unknown. Preserve the employer's required subject/reference if specified.

The user's engineering sample establishes structure and tone only. Do not transfer its circuit design, microcontroller or signal-processing claims to another profession. Replace "marge d’erreur nulle", "systématiquement ... de haut niveau" and "élève les standards" with specific supported work unless the exact claim is substantiated. Introduce a technical portfolio only if an actual suitable portfolio exists. The direct introduction above replaces the unsupported comparison "La plupart des candidats..." and the claim "Je n’envoie pas de modèles standard", while retaining the user's question-led approach.

French regression check: both styles must be complete French letters; Style 2 must retain the subject pattern, salutation, three numbered questions, contribution paragraph, conditional interview invitation and signature. No engineering evidence may appear merely because this example uses that profession.


## Get job done style clarification — 2026-10-30

Source: the user supplied a midwife letter and named its format **Get job done style**. The supplied ordinary application subject supersedes the earlier “different application” subject. Preserve the two-style default, with Evidence-led professional as Style 1 and Get job done style as Style 2. Read `docs/COVER-LETTER-STYLES.md` for reusable EN/FR structures and university adaptation. Keep `direct_questions` as a compatibility alias; it does not create a third style. Internal style labels belong in filenames and delivery notes, not in the letter subject/body. Personal details and clinical claims in the sample are not reusable candidate evidence.
