"""French CV intake checks and artifact-bound human review."""
import hashlib
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from .french_review import review
from .io_utils import extract_text, write_json
from .state import set_gate

GATE = 'french_cv'


def fingerprint(state):
    value = state.get('artifacts', {}).get('cv')
    if not value or not Path(value).is_file():
        return None
    return hashlib.sha256(Path(value).read_bytes()).hexdigest()


def review_is_current(state):
    gate = state.get('gates', {}).get(GATE, {})
    digest = fingerprint(state)
    return bool(digest and gate.get('status') == 'PASS' and
                str(gate.get('notes') or '').strip() and gate.get('artifact_sha256') == digest)


def check_artifact(state):
    value = state.get('artifacts', {}).get('cv')
    digest = fingerprint(state)
    try:
        if not digest:
            raise ValueError('No existing CV is registered.')
        text = extract_text(Path(value))
        if not text.strip():
            raise ValueError('No text extracted; OCR or a readable document is required.')
        result = review({'text': text})
    except (OSError, ValueError, RuntimeError, zipfile.BadZipFile, ET.ParseError) as exc:
        result = {'status': 'BLOCKED', 'findings': [{'code': 'FR-EXTRACTION-01', 'severity': 'error', 'message': str(exc)}], 'release_approved': False}
    result['artifact_sha256'] = digest
    result['artifact'] = value
    return result


def run_checks(workspace, application_id, state):
    result = check_artifact(state)
    root = workspace / 'applications' / application_id
    report = root / 'reports/french-cv.json'
    packet = root / 'packets/review-french-cv.json'
    write_json(report, result)
    write_json(packet, {
        'command': 'review-french-cv',
        'owners': ['Candidate Profile', 'Resume/CV Architect', 'International Market', 'Artifact QA'],
        'report': str(report), 'artifact_sha256': result['artifact_sha256'],
        'reference': 'reference_modules/french/README.md',
        'required_review': ['Confirm chronology and duplicates', 'Check title/profile alignment and explained transitions', 'Verify claims and rendered reading order'],
        'approval_granted': False,
    })
    state.setdefault('sources', {})['french_cv_report'] = str(report)
    set_gate(state, GATE, 'BLOCKED' if result['status'] == 'BLOCKED' else 'NOT_RUN',
             'French CV preflight completed; resolve errors and attest specialist review of current artifact.')
    set_gate(state, 'final_release', 'NOT_RUN', 'French CV changed or rechecked; fresh release required.')
    state['release_status'] = 'NOT_READY'
    state['next_action'] = {'command': 'review-french-cv', 'packet': str(packet)}
    return result
