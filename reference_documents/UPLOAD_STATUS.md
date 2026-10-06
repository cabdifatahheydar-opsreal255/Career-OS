# Binary Reference Upload Status

## Current verification

**11 / 14 required binary sources are verified exactly.**

Career OS CI confirmed the following:

- 4 / 5 canonical career-reference PDFs: exact match
- 7 / 7 required CV PDF/DOCX source templates: exact match
- 0 / 2 required JPG design references: uploaded copies differ from the canonical originals

I also reorganized the uploaded CV templates into their correct repository path:
`templates/cv/source-files/`.

## Remaining 3 files

### Missing canonical PDF

`reference_documents/CV eksempler ENG Experienced A4 0924.pdf`

Expected:
- bytes: 226,587
- SHA-256: `3d6f47f29b1fd487dc38cf906ff94ef9613f8c050157a30b4caaafba713987da`
- Git blob SHA-1: `5b9b75b40108abef0d7ae3a9ca2b1a906706f0e6`

### JPG reference 1 — uploaded copy is not byte-identical

`templates/cv/references/63b38b5bac64075a73572db872f29878.jpg`

Canonical expected:
- bytes: 192,411
- SHA-256: `65d68c61243e6da83c4091b6af9802770dfedda6ccece39a677e97e81bb451d7`

Current GitHub upload:
- bytes: 86,418
- SHA-256: `efa4000411d38afb1c4e604a031caedb7f1fb580d3ecc0cc9a545210fcf94b61`

### JPG reference 2 — uploaded copy is not byte-identical

`templates/cv/references/709326fd91731aa29ef82cc78ddd64ee.jpg`

Canonical expected:
- bytes: 222,495
- SHA-256: `a9065dc2eeaa8f45bddd4f63d271c75c67699c2c426a53abb8ccf4ca57f38d63`

Current GitHub upload:
- bytes: 105,856
- SHA-256: `f7990bb1d96960bc7ad3fd8e84f333f78d2629db0a0d59a04531e9e2848a10cc`

## Completion rule

Do not mark the binary-source migration fully complete until all 14 required files pass the integrity verifier.

The repository workflow runs:
`python tests/verify_binary_sources.py`

A green workflow means the expected source set is intact.
