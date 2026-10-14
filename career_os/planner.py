from __future__ import annotations

from pathlib import Path
from typing import Any, Dict
from . import french_workflow
from .cover_letter import COVER_LETTER_GATES, review_is_current

def next_action(workspace: Path, application_id: str, state: Dict[str, Any]) -> Dict[str, Any]:
    root = workspace / "applications" / application_id
    inputs = root / "inputs"
    reports = root / "reports"
    artifacts = root / "artifacts"

    if not (inputs / "evidence.json").exists():
        return {"command": "ingest-evidence", "reason": "No normalized evidence bundle is present."}
    if state.get("gates", {}).get("evidence_integrity", {}).get("status") != "PASS":
        return {"command": "verify-evidence", "reason": "Evidence bundle exists but evidence_integrity gate has not passed."}
    if not (inputs / "vacancy.json").exists():
        return {"command": "ingest-vacancy", "reason": "No normalized vacancy bundle is present."}
    if not (reports / "fit.json").exists():
        return {"command": "score-fit", "reason": "Fit analysis has not been computed."}
    if not (inputs / "positioning.json").exists():
        return {"command": "set-positioning", "reason": "Application positioning is not locked."}
    if not state.get("artifacts", {}).get("cv"):
        return {"command": "build-cv", "reason": "CV artifact has not been registered."}
    if state.get("document_language") == "fr" and not french_workflow.review_is_current(state):
        return {"command": "review-french-cv", "reason": "Current French CV needs preflight corrections and specialist review."}
    if not state.get("artifacts", {}).get("cover_letter"):
        return {"command": "build-cover-letter", "reason": "Cover-letter artifact has not been registered."}
    pending_letter_reviews = [g for g in COVER_LETTER_GATES if not review_is_current(state, g)]
    if pending_letter_reviews:
        return {"command": "review-cover-letter", "reason": "Current letter needs specialist review: " + ", ".join(pending_letter_reviews)}
    if state.get("gates", {}).get("ats", {}).get("status") != "PASS":
        return {"command": "run-ats", "reason": "ATS gate has not passed."}
    if state.get("gates", {}).get("human_voice", {}).get("status") != "PASS":
        return {"command": "review-human-voice", "reason": "Human Voice gate has not passed."}
    if state.get("gates", {}).get("regression", {}).get("status") != "PASS":
        return {"command": "compare-versions", "reason": "Regression gate has not passed."}
    if state.get("gates", {}).get("cross_document", {}).get("status") != "PASS":
        return {"command": "cross-document-check", "reason": "Cross-document gate has not passed."}
    if state.get("gates", {}).get("artifact_qa", {}).get("status") != "PASS":
        return {"command": "render-qa", "reason": "Artifact QA gate has not passed."}
    if state.get("gates", {}).get("success_gate", {}).get("status") != "PASS":
        return {"command": "success-gate", "reason": "Positive Success Gate has not passed."}
    if state.get("gates", {}).get("final_release", {}).get("status") != "PASS":
        return {"command": "final-release", "reason": "Final Release has not passed."}
    return {"command": "ready-to-submit", "reason": "All release gates have passed. External submission still requires explicit user authorization."}


