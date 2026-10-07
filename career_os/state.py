from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

DEFAULT_STATE = {
    "application_id": None,
    "job_title": None,
    "employer": None,
    "current_stage": "INTAKE",
    "overall_status": "ACTIVE",
    "release_status": "NOT_READY",
    "submission_authorized": False,
    "sources": {},
    "artifacts": {},
    "scores": {},
    "gates": {},
    "open_issues": [],
    "next_action": None,
    "history": [],
}

STAGE_ORDER = [
    "INTAKE",
    "EVIDENCE_LOCK",
    "VACANCY_LOCK",
    "ELIGIBILITY_CHECK",
    "FIT_ANALYSIS",
    "POSITIONING",
    "EVIDENCE_DENSITY_MAP",
    "PROFILE_COMPOSED",
    "CV_COMPOSED",
    "COVER_LETTER_COMPOSED",
    "ATS_EVIDENCE_MAP",
    "HUMAN_VOICE",
    "REGRESSION_CHECK",
    "CROSS_DOCUMENT_CHECK",
    "RENDER",
    "VISUAL_QA",
    "SUCCESS_GATE",
    "FINAL_RELEASE",
    "READY_TO_SUBMIT",
    "SUBMITTED_FROZEN",
]

GATE_STATUSES = {"NOT_RUN", "PASS", "PASS_WITH_WARNING", "BLOCKED", "NOT_APPLICABLE"}

def load_state(path: Path) -> Dict[str, Any]:
    if not path.exists():
        raise FileNotFoundError(f"Application state not found: {path}")
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)

def save_state(path: Path, state: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as fh:
        json.dump(state, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

def advance_stage(state: Dict[str, Any], stage: str, event: str) -> None:
    if stage not in STAGE_ORDER:
        raise ValueError(f"Unknown stage: {stage}")
    state["current_stage"] = stage
    state.setdefault("history", []).append({"event": event, "stage": stage})

def set_gate(state: Dict[str, Any], gate: str, status: str, notes: str | None = None) -> None:
    if status not in GATE_STATUSES:
        raise ValueError(f"Invalid gate status: {status}")
    state.setdefault("gates", {})[gate] = {"status": status, "notes": notes}

def record_event(state: Dict[str, Any], event: str, **details: Any) -> None:
    item = {"event": event}
    item.update(details)
    state.setdefault("history", []).append(item)
