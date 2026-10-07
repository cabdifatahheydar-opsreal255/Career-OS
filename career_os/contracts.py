from __future__ import annotations

COMMANDS = {
    "new-application": {
        "owner": "Orchestrator",
        "requires": [],
        "produces": ["application state", "workspace"],
        "next_stage": "INTAKE",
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
        "produces": ["cover-letter draft task packet"],
        "next_stage": "COVER_LETTER_COMPOSED",
    },
    "run-ats": {
        "owner": "ATS Specialist",
        "requires": ["CV content", "vacancy requirements"],
        "produces": ["ATS evidence-map task packet"],
        "next_stage": "ATS_EVIDENCE_MAP",
    },
    "render-qa": {
        "owner": "Artifact QA Specialist",
        "requires": ["rendered PDF/DOCX"],
        "produces": ["rendered QA task packet"],
        "next_stage": "VISUAL_QA",
    },
    "final-release": {
        "owner": "Final Release Manager",
        "requires": ["all hard gates"],
        "produces": ["release decision"],
        "next_stage": "FINAL_RELEASE",
    },
}
