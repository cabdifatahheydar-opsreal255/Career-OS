from __future__ import annotations

import re
from typing import Any, Dict, Iterable, List

from .io_utils import contains_term

STANDARD_HEADINGS = [
    "professional profile",
    "professional summary",
    "experience",
    "clinical experience",
    "professional experience",
    "education",
    "skills",
    "core competencies",
    "training",
    "certifications",
    "languages",
]

def _terms(vacancy: Dict[str, Any]) -> List[str]:
    direct = vacancy.get("ats_terms", [])
    terms: List[str] = [str(x).strip() for x in direct if str(x).strip()]
    for req in vacancy.get("requirements", []):
        for term in req.get("terms", []):
            term = str(term).strip()
            if term:
                terms.append(term)
    seen = set()
    out = []
    for term in terms:
        key = term.lower()
        if key not in seen:
            seen.add(key)
            out.append(term)
    return out

def _critical_terms(vacancy: Dict[str, Any]) -> List[str]:
    out: List[str] = []
    for req in vacancy.get("requirements", []):
        if str(req.get("importance", "")).upper() != "CRITICAL":
            continue
        out.extend(str(t).strip() for t in req.get("terms", []) if str(t).strip())
    return list(dict.fromkeys(out))

def score_ats(text: str, vacancy: Dict[str, Any], evidence: Dict[str, Any] | None = None) -> Dict[str, Any]:
    low = text.lower()
    all_terms = _terms(vacancy)
    critical = _critical_terms(vacancy)
    found = [t for t in all_terms if contains_term(text, t)]
    missing = [t for t in all_terms if t not in found]
    found_critical = [t for t in critical if contains_term(text, t)]

    critical_cov = (len(found_critical) / len(critical)) if critical else 1.0
    all_cov = (len(found) / len(all_terms)) if all_terms else 1.0

    title = str(vacancy.get("job_title", "")).strip()
    role_hit = bool(title and title.lower() in low)

    heading_hits = [h for h in STANDARD_HEADINGS if h in low]
    structure_ratio = min(len(heading_hits) / 5.0, 1.0)

    chronology = bool(re.search(
        r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\s+\d{4}\b|\b(?:19|20)\d{2}\s*[-–—]\s*(?:19|20)\d{2}\b",
        text,
        flags=re.IGNORECASE,
    ))
    extractable = len(text.strip()) >= 120
    contact = bool(re.search(r"[^\s@]+@[^\s@]+\.[^\s@]+", text)) and bool(
        re.search(r"\+?\d[\d\s().-]{7,}\d", text)
    )

    score = (
        25 * critical_cov
        + 20 * all_cov
        + 15 * (1.0 if role_hit else 0.0)
        + 15 * structure_ratio
        + 10 * (1.0 if chronology else 0.0)
        + 10 * (1.0 if extractable else 0.0)
        + 5 * (1.0 if contact else 0.0)
    )

    unsupported_hits: List[str] = []
    penalty = 0.0
    if evidence and evidence.get("supported_terms"):
        supported = {str(t).lower() for t in evidence.get("supported_terms", [])}
        unsupported_hits = [t for t in found if t.lower() not in supported]
        penalty = min(10.0, len(unsupported_hits) * 2.0)

    final = max(0.0, round(score - penalty, 1))
    return {
        "ats_retrievability_score": final,
        "internal_estimate_only": True,
        "critical_term_coverage": round(critical_cov * 100, 1),
        "all_term_coverage": round(all_cov * 100, 1),
        "role_title_found": role_hit,
        "heading_hits": heading_hits,
        "chronology_detected": chronology,
        "plain_text_extractable": extractable,
        "contact_extractable": contact,
        "terms_found": found,
        "terms_missing": missing,
        "unsupported_keyword_hits": unsupported_hits,
        "unsupported_keyword_penalty": penalty,
        "disclaimer": "ATS retrievability is not employer ATS score, eligibility, ranking certainty, or hiring probability.",
    }
