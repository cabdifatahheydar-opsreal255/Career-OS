# Binary Reference Upload Status

## Status: COMPLETE

Career OS binary-source migration is complete.

The repository now contains the full required binary reference set and the integrity workflow passes.

## Verified canonical source set

### Career-reference documents

- `reference_documents/Transferable-Skills-and-Action-Words.pdf`
- `reference_documents/Harvard_RESUMES_and_COVER_LETTERS_OFFICE.pdf`
- `reference_documents/CV eksempler ENG Experienced A4 0924.pdf`
- `reference_documents/cambridgecvsandapplications.pdf`
- `reference_documents/2024-gsas-cvs-and-cover-letters.pdf`

### CV source templates

All seven required PDF/DOCX templates under:

`templates/cv/source-files/`

### Canonical visual design references

The original two user-selected JPG references were converted into PDFs without recompressing the embedded original images, then uploaded and verified exactly:

- `templates/cv/references/James_Carter_CV_Reference.pdf`
- `templates/cv/references/Emma_Thompson_CV_Reference.pdf`

These PDFs replace the earlier JPG integrity requirement.

## Verification

Career OS CI runs:

`python tests/verify_binary_sources.py`

The updated canonical source set passes the integrity check.

## Rule

Binary reference files are source material and visual examples. They are never candidate evidence.
