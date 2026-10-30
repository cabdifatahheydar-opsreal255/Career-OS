# Cover letter styles

## Default pair

For a cover letter or university motivation letter, deliver two complete alternatives from the same locked candidate facts and target context:

1. **Evidence-led professional** (`evidence_led`): a specific evidence-led opening, one or two relevant examples, a target connection and a concise close.
2. **Get job done style** (`get_job_done`): an introduction, exactly three numbered evidence-backed questions, a short background/contribution paragraph and a conditional interview invitation.

Source: standing pair preference from 2026-10-20; user-named Get job done style and ordinary application subject supplied 2026-10-30. This refines the existing question-led alternative; do not add a third default letter. Accept `direct_questions` as a legacy alias for `get_job_done`.

A later explicit request for one style overrides the pair. Recipient-required formats and subjects control submission. An incompatible requested alternative may be a private internal draft, never a compliant submission by implication. Avoid questions to the user merely to select a style before drafting the pair.

## Common requirements

- Load the current Application Writing skill and both hook/header standards before drafting. Record revision, target need/source, accurate candidate identity, approved claim IDs and known gaps.
- Use the recipient's language unless instructed otherwise. Do not create extra language variants automatically.
- Begin with date, recipient/team, organization, location when known, subject and salutation. Put candidate name and confirmed contact details in the signature/footer, without a copied CV header.
- Use a standard subject: `Application for [role] at [organization]`; `Candidature au poste de [intitulé] – [organisation]`; for admissions, `Candidature au [programme] – [université]`. Follow any required reference verbatim.
- Do not insert `Different Application`, `Candidature différente`, or internal style labels into recipient-facing prose unless explicitly requested. Keep style names in filenames/delivery notes.
- Treat questions as factual claims: source every qualification, task, date, status, tool and outcome. Do not import the example applicant's name, hospitals, unpaid status, degree, phone, email or clinical duties into another application.
- Omit unsupported adjectives such as reliable/careful unless evidenced. Never promise admission, an interview or a job. Show unresolved eligibility gaps honestly.

## Style 1 — Evidence-led professional

Use a role/programme-specific opening that surfaces the strongest relevant approved evidence. Follow with one or two examples, their connection to the target and a concise invitation to discuss the application. University letters should explain the real study objective and preparation, without inventing academic achievements or institutional features.

## Style 2 — Get job done style

Preserve this order:

1. Short confident introduction inviting three direct questions.
2. Exactly three numbered questions, each about a distinct relevant claim or evidence group.
3. One short paragraph connecting the actual background to the target and realistic contribution or study objective.
4. Conditional invitation to an interview, then signoff, candidate name and confirmed contact details.

Question 1 carries the accurate identity and strongest evidence. Question 2 adds methods, tools, experience or preparation. Question 3 adds a distinct supported contribution or engagement. Repeating the same claim three times does not satisfy the structure. If three supported questions cannot be formed, identify missing evidence; do not invent a third strength.

For this style, introduction plus question 1 is the opening review unit. This is the existing narrowly scoped question-format exception; all other evidence, eligibility, layout and release gates apply independently to both letters.

### English job template

```text
[Date]
[Hiring team]
[Organization]
[Location, if known]

Subject: Application for [role] at [organization]

Dear Hiring Team,

For your [role] position at [organization], I have three direct questions for your hiring team:

1. Would you be interested in bringing in a [accurate identity] with [strongest supported relevant evidence]?
2. Would you be interested in a candidate who [second distinct supported activity, method or tool relevant to the role]?
3. Would you be interested in a candidate whose [third supported evidence group] could support [verified team need]?

My background combines [approved qualification/context] with [approved practical experience]. I would bring [realistic evidenced contribution] to [organization/team].

If you answered yes to these questions, I would welcome an interview to discuss how I could contribute to [organization].

Yours sincerely,
[Candidate name]
[Phone] | [Email]
```

### French job template

```text
[Date]
[Équipe de recrutement]
[Organisation]
[Lieu, si connu]

Objet : Candidature au poste de [intitulé] – [organisation]

Madame, Monsieur,

Pour votre poste de [intitulé], j’ai trois questions directes à votre équipe de recrutement :

1. Seriez-vous intéressés par un profil de [identité exacte] ayant [preuve principale vérifiée] ?
2. Seriez-vous intéressés par un candidat qui [deuxième activité, méthode ou outil étayé] ?
3. Seriez-vous intéressés par un candidat dont [troisième élément étayé] pourrait répondre à [besoin confirmé] ?

Mon parcours associe [formation ou contexte confirmé] et [expérience confirmée]. Je souhaite mettre [capacité étayée] au service de [organisation/équipe].

Si vous avez répondu oui à ces questions, je serais heureux de vous rencontrer pour discuter de ma contribution à [organisation].

Cordialement,
[Nom]
[Téléphone] | [Courriel]
```

### University adaptation

Address the admissions team; use candidature/intégration, never embauche or a nonexistent vacancy. In French, introduce `Pour la prochaine session du [programme], j’ai trois questions à votre équipe d’admission`. Ground questions in actual prior study, language preparation and relevant engagement. Keep certificates of online course completion distinct from formal language-exam diplomas. Explain learning needs honestly. Close with a conditional invitation to discuss the study project, rather than promising a job contribution.

## Delivery and review

Export separate PDF and DOCX files per requested style/format. Use filenames such as `cover_letter_evidence_led` and `cover_letter_get_job_done`; do not merge the styles. Record per-variant claim maps, hook review, rendered business-letter layout review, fingerprints and cross-document checks. Give a brief context-based recommendation without guarantees.

The runtime still registers one user-selected letter in `artifacts.cover_letter`; keep alternatives private and do not auto-select or overwrite. Draft generation and file delivery do not authorize submission. Sending requires the user's explicit authorization and destination verification.

## Acceptance checks

- Ordinary request yields both IDs; explicit selection yields one; legacy alias resolves to Get job done style.
- Job and university contexts preserve distinct appropriate terminology.
- Get job done style has exactly three supported numbered questions and a conditional interview close.
- Subject is conventional; sample facts and contact details never migrate to another candidate.
- Both artifacts pass their own current hook/layout reviews after edits or exports.
