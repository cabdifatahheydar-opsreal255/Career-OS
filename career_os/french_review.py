"""Conservative French CV preflight; never grants release approval."""
import argparse
import calendar
import datetime as dt
import hashlib
import json
import re
import unicodedata
from collections import Counter


def normalized(value):
    return ' '.join(unicodedata.normalize('NFC', value).casefold().replace('’', "'").split())


def date_bounds(value):
    value = normalized(value)
    months = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']
    try:
        if re.fullmatch(r'\d{4}', value):
            year = int(value)
            return dt.date(year, 1, 1), dt.date(year, 12, 31)
        match = re.fullmatch(r'(\d{1,2})/(\d{4})', value)
        if match:
            month, year = map(int, match.groups())
        elif re.fullmatch(r'\S+ \d{4}', value) and value.split()[0] in months:
            name, year = value.split()
            month, year = months.index(name) + 1, int(year)
        else:
            date = dt.date.fromisoformat(value)
            return date, date
        return dt.date(year, month, 1), dt.date(year, month, calendar.monthrange(year, month)[1])
    except (ValueError, OverflowError):
        return None


def review(payload):
    if not isinstance(payload, dict) or not isinstance(payload.get('text'), str):
        raise ValueError('text must be a string')
    records = payload.get('experiences', [])
    if not isinstance(records, list) or any(not isinstance(r, dict) or any(not isinstance(r.get(k, ''), str) for k in ('role', 'employer', 'start', 'end')) for r in records):
        raise ValueError('experiences must be objects with string role/employer/start/end fields')
    alignment = payload.get('role_alignment_review', 'not_reviewed')
    if alignment not in ('not_reviewed', 'aligned', 'mismatch', 'transition_explained'):
        raise ValueError('invalid role_alignment_review')
    findings = []
    def add(code, severity, location, message):
        findings.append(dict(code=code, severity=severity, location=location, message=message))
    text = normalized(payload['text'])
    if re.search(r'\blogiciel\s*\d+\b|\bnom du logiciel\b', text):
        add('FR-PLACEHOLDER-01', 'error', 'text', 'Remplacer les logiciels fictifs par des informations confirmées.')
    for match in re.finditer(r'\b(\d{4})\s*(?:à|au|[-–—])\s*(\d{4})\b', text):
        if int(match[1]) > int(match[2]):
            add('FR-DATE-01', 'error', 'text', 'Dates inversées : vérifier la source, sans correction automatique.')
    sentences = [s.strip() for s in re.split(r'[.!?]+', text) if len(s.split()) >= 12]
    if any(count > 1 for count in Counter(sentences).values()):
        add('FR-TEXT-01', 'review', 'text', 'Phrase longue répétée : vérifier la pertinence.')
    seen = set()
    for i, record in enumerate(records):
        location = f'experiences[{i}]'
        key = tuple(normalized(record.get(k, '')) for k in ('role', 'employer', 'start', 'end'))
        if all(key):
            if key in seen:
                add('FR-DUP-01', 'review', location, 'Expérience identique : confirmer avant suppression.')
            seen.add(key)
        start, end = date_bounds(key[2]), date_bounds(key[3])
        ongoing = key[3] in ('présent', 'aujourd\'hui', 'en cours', 'à ce jour')
        if start and end and start[0] > end[1]:
            add('FR-DATE-01', 'error', location, 'Dates inversées : confirmer les dates originales.')
        elif not start or (not end and not ongoing):
            add('FR-DATE-REVIEW', 'review', location, 'Date manquante ou non reconnue : vérification humaine.')
    if alignment in ('not_reviewed', 'mismatch'):
        add('FR-ALIGN-01', 'review', 'role_alignment_review', 'Vérifier la cohérence du titre et du parcours, y compris une reconversion expliquée.')
    if not records:
        add('FR-COVERAGE-01', 'review', 'experiences', 'Chronologie structurée et doublons non vérifiés.')
    return dict(status='BLOCKED' if any(f['severity'] == 'error' for f in findings) else 'REVIEW_REQUIRED' if findings else 'CHECKS_CLEAR', findings=findings, release_approved=False,
                input_sha256=hashlib.sha256(json.dumps(payload, ensure_ascii=False, sort_keys=True).encode()).hexdigest(),
                coverage=dict(text_rules=True, structured_experiences=bool(records), semantic_alignment='human_supplied', visual_layout=False))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', required=True)
    args = parser.parse_args(argv)
    try:
        with open(args.input, encoding='utf-8') as source:
            result = review(json.load(source))
    except (OSError, ValueError) as exc:
        print(json.dumps({'status': 'INVALID_INPUT', 'message': str(exc)}))
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 2 if result['status'] == 'BLOCKED' else 0


if __name__ == '__main__':
    raise SystemExit(main())
