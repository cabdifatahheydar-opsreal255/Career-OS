from __future__ import annotations

COMMANDS = {
    "review-french-cv": {
        "owner": "Candidate Profile + Resume/CV Architect + International Market + Artifact QA",
        "requires": ["registered CV"],
        "produces": ["French preflight report", "specialist review packet"],
        "next_stage": "REGRESSION_CHECK",
    },
    "new-application": {
        "owner": "Orchestrator",
        "requires": [],
        "produces": ["application state", "workspace"],
        "next_stage": "INTAKE",
    },
    "ingest-evidence": {
        "owner": "Evidence Investigator",
        "requires": ["application state", "normalized evidence JSON"],
        "produces": ["runtime evidence bundle"],
        "next_stage": "EVIDENCE_LOCK",
    },
    "verify-evidence": {
        "owner": "Evidence Investigator",
        "requires": ["runtime evidence bundle"],
        "produces": ["evidence verification packet"],
        "next_stage": "EVIDENCE_LOCK",
    },
    "fetch-vacancy": {
        "owner": "Vacancy Intelligence Analyst",
        "requires": ["vacancy URL"],
        "produces": ["vacancy source text", "normalization packet"],
        "next_stage": "INTAKE",
    },
    "normalize-vacancy": {
        "owner": "Vacancy Intelligence Analyst",
        "requires": ["vacancy source text"],
        "produces": ["normalized vacancy packet"],
        "next_stage": "VACANCY_LOCK",
    },
    "ingest-vacancy": {
        "owner": "Vacancy Intelligence Analyst",
        "requires": ["normalized vacancy JSON"],
        "produces": ["runtime vacancy bundle"],
        "next_stage": "VACANCY_LOCK",
    },
    "score-fit": {
        "owner": "Fit & Gap Analyst",
        "requires": ["normalized vacancy requirements with match classes"],
        "produces": ["deterministic fit report"],
        "next_stage": "FIT_ANALYSIS",
    },
    "set-positioning": {
        "owner": "Positioning Strategist",
        "requires": ["positioning JSON"],
        "produces": ["locked positioning input"],
        "next_stage": "POSITIONING",
    },
    "audit-cv": {
        "owner": "Resume/CV Architect + Artifact QA",
        "requires": ["application state", "candidate source or CV"],
        "produces": ["CV audit packet"],
        "next_stage": "REGRESSION_CHECK",
    },
    "build-cv": {
        "owner": "Resume/CV Architect",
        "requires": ["evidence", "vacancy", "positioning", "market"],
        "produces": ["CV draft task packet"],
        "next_stage": "CV_COMPOSED",
    },
    "build-cover-letter": {
        "owner": "Application Writing Specialist",
        "requires": ["evidence", "vacancy", "positioning"],
        "produces": ["cover-letter draft task packet with required specialist pre-writing evidence/hook/layout checks"],
        "next_stage": "COVER_LETTER_COMPOSED",
    },
    "review-cover-letter": {
        "owner": "Application Writing Specialist + Artifact QA",
        "requires": ["current cover-letter artifact", "locked evidence", "vacancy", "rendered page images"],
        "produces": ["task packet requiring specialist hook and rendered business-letter layout reviews"],
        "next_stage": "COVER_LETTER_COMPOSED",
    },
    "review-human-voice": {
        "owner": "Anti-AI & Human Voice Editor",
        "requires": ["candidate-facing draft"],
        "produces": ["human voice review packet"],
        "next_stage": "HUMAN_VOICE",
    },
    "cross-document-check": {
        "owner": "Artifact QA + Application Writing",
        "requires": ["CV", "cover letter", "locked evidence"],
        "produces": ["cross-document consistency packet"],
        "next_stage": "CROSS_DOCUMENT_CHECK",
    },
    "success-gate": {
        "owner": "Final Release Manager",
        "requires": ["quality reports", "final candidate-facing artifacts"],
        "produces": ["positive success-gate packet"],
        "next_stage": "SUCCESS_GATE",
    },
    "run-ats": {
        "owner": "ATS Specialist",
        "requires": ["CV artifact", "vacancy requirements"],
        "produces": ["deterministic ATS retrievability report"],
        "next_stage": "ATS_EVIDENCE_MAP",
    },
    "compare-versions": {
        "owner": "Evidence Preservation / Regression Gate",
        "requires": ["old artifact", "new artifact"],
        "produces": ["regression report"],
        "next_stage": "REGRESSION_CHECK",
    },
    "render-pdf": {
        "owner": "Artifact QA Specialist",
        "requires": ["DOCX or PDF artifact"],
        "produces": ["PDF artifact"],
        "next_stage": "RENDER",
    },
    "render-qa": {
        "owner": "Artifact QA Specialist",
        "requires": ["rendered PDF"],
        "produces": ["rendered QA assets", "machine QA report"],
        "next_stage": "VISUAL_QA",
    },
    "final-release": {
        "owner": "Final Release Manager",
        "requires": ["all hard gates"],
        "produces": ["release decision"],
        "next_stage": "FINAL_RELEASE",
    },
    "register-artifact": {
        "owner": "Orchestrator",
        "requires": ["generated artifact"],
        "produces": ["registered runtime artifact"],
        "next_stage": "CV_COMPOSED",
    },
    "set-gate": {
        "owner": "Orchestrator",
        "requires": ["specialist or deterministic gate result"],
        "produces": ["updated gate state"],
        "next_stage": "INTAKE",
    },
    "run-application": {
        "owner": "Orchestrator",
        "requires": ["application state"],
        "produces": ["next valid action"],
        "next_stage": "INTAKE",
    },
}


