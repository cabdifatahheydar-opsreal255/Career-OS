from __future__ import annotations

from typing import Any, Dict, Iterable, List, Tuple

IMPORTANCE_WEIGHTS = {"CRITICAL": 5.0, "HIGH": 4.0, "MEDIUM": 2.0, "LOW": 1.0}
EXPLICITNESS_WEIGHTS = {
    "REQUIRED": 1.00,
    "ESSENTIAL": 1.00,
    "MUST": 1.00,
    "PREFERRED": 0.65,
    "DESIRABLE": 0.40,
    "INFERRED": 0.25,
}
MATCH_VALUES = {
    "DIRECT_STRONG": 1.00,
    "DIRECT_MODERATE": 0.85,
    "DIRECT_WEAK": 0.70,
    "BRIDGE_STRONG": 0.70,
    "BRIDGE_MODERATE": 0.55,
    "BRIDGE_WEAK": 0.35,
    "MANAGEABLE_GAP": 0.15,
    "SERIOUS_GAP": 0.05,
    "BLOCKING": 0.0,
}

def fit_score(vacancy: Dict[str, Any]) -> Dict[str, Any]:
    requirements = vacancy.get("requirements", [])
    rows: List[Dict[str, Any]] = []
    total_weight = 0.0
    weighted = 0.0
    incomplete: List[str] = []
    blocking: List[str] = []

    for idx, req in enumerate(requirements):
        rid = req.get("requirement_id") or f"R{idx+1}"
        importance = str(req.get("importance", "MEDIUM")).upper()
        explicitness = str(req.get("explicitness", "REQUIRED")).upper()
        match_class = req.get("match_class")
        base_weight = IMPORTANCE_WEIGHTS.get(importance, 2.0)
        explicit = EXPLICITNESS_WEIGHTS.get(explicitness, 1.0)
        weight = base_weight * explicit
        total_weight += weight

        if not match_class:
            incomplete.append(rid)
            value = None
        else:
            match_class = str(match_class).upper()
            if match_class not in MATCH_VALUES:
                raise ValueError(f"Unknown match_class for {rid}: {match_class}")
            value = MATCH_VALUES[match_class]
            weighted += weight * value
            if match_class == "BLOCKING":
                blocking.append(rid)

        rows.append({
            "requirement_id": rid,
            "text": req.get("text"),
            "importance": importance,
            "explicitness": explicitness,
            "match_class": match_class,
            "weight": round(weight, 3),
            "match_value": value,
            "evidence_claim_ids": req.get("evidence_claim_ids", []),
        })

    if not requirements:
        return {
            "fit_score": None,
            "band": "NOT_SCORED",
            "recommendation": "NEEDS_REQUIREMENTS",
            "complete": False,
            "requirements": [],
            "blocking_requirements": [],
            "incomplete_requirements": [],
        }

    if incomplete:
        return {
            "fit_score": None,
            "band": "INCOMPLETE",
            "recommendation": "NEEDS_MATCH_MAPPING",
            "complete": False,
            "requirements": rows,
            "blocking_requirements": blocking,
            "incomplete_requirements": incomplete,
        }

    score = round((weighted / total_weight) * 100, 1) if total_weight else 0.0
    if score >= 85:
        band = "STRONG"
        recommendation = "APPLY_STRONGLY"
    elif score >= 72:
        band = "COMPETITIVE"
        recommendation = "APPLY"
    elif score >= 60:
        band = "STRETCH"
        recommendation = "APPLY_AS_STRETCH"
    elif score >= 45:
        band = "WEAK"
        recommendation = "DO_NOT_PRIORITIZE"
    else:
        band = "POOR"
        recommendation = "DO_NOT_PRIORITIZE"

    if blocking:
        recommendation = "APPLY_ONLY_IF_GAP_RESOLVED"

    return {
        "fit_score": score,
        "band": band,
        "recommendation": recommendation,
        "complete": True,
        "requirements": rows,
        "blocking_requirements": blocking,
        "incomplete_requirements": [],
    }
