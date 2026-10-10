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

