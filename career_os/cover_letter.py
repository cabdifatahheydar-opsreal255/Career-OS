"""Artifact-bound specialist review gates; these do not judge prose automatically."""
from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any, Dict

COVER_LETTER_GATES = ("cover_letter_hook", "cover_letter_layout")
COVER_LETTER_STANDARDS = [
    "skills/quality-gates/COVER_LETTER_OPENING_HOOK_STANDARD.md",
    "skills/quality-gates/COVER_LETTER_HEADER_BUSINESS_STRUCTURE_STANDARD.md",
    "docs/COVER-LETTER-STYLES.md",
]

COVER_LETTER_STYLES = (
    {"id": "evidence_led", "name": "Evidence-led professional", "opening_review_unit": "first_two_sentences"},
    {"id": "get_job_done", "name": "Get job done style", "opening_review_unit": "introduction_and_question_1"},
)


def resolve_cover_letter_styles(requested: str | None = None) -> list[dict[str, str]]:
    """Return the default pair or an explicit single style; never select a release artifact."""
    if requested is None:
        return [dict(style) for style in COVER_LETTER_STYLES]
    requested = {"direct_questions": "get_job_done"}.get(requested, requested)
    for style in COVER_LETTER_STYLES:
        if style["id"] == requested:
            return [dict(style)]
    raise ValueError(f"Unknown cover-letter style: {requested}")


def fingerprint(state: Dict[str, Any]) -> str | None:
    artifact = state.get("artifacts", {}).get("cover_letter")
    if not artifact or not Path(artifact).is_file():
        return None
    return hashlib.sha256(Path(artifact).read_bytes()).hexdigest()


def review_is_current(state: Dict[str, Any], gate: str) -> bool:
    review = state.get("gates", {}).get(gate, {})
    digest = fingerprint(state)
    return bool(
        digest
        and review.get("status") == "PASS"
        and str(review.get("notes") or "").strip()
        and review.get("artifact_sha256") == digest
    )


def invalidate_reviews(state: Dict[str, Any]) -> None:
    for gate in COVER_LETTER_GATES:
        state.setdefault("gates", {})[gate] = {
            "status": "NOT_RUN",
            "notes": "Letter registered or exported; review the current artifact.",
        }
    state.setdefault("gates", {})["final_release"] = {
        "status": "NOT_RUN", "notes": "Cover letter changed; fresh release required.",
    }
    state["release_status"] = "NOT_READY"

