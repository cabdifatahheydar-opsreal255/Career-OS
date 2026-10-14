import copy
import json
from pathlib import Path
import subprocess
import sys
import unittest
from career_os.french_review import date_bounds, review

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT / 'tests/fixtures/french/cases.json').read_text())

class FrenchReviewTests(unittest.TestCase):
    def test_reference_cases(self):
        for case in CASES:
            with self.subTest(case=case['name']):
                source = copy.deepcopy(case['input'])
                result = review(source)
                self.assertEqual(set(case['expected_codes']), {f['code'] for f in result['findings']})
                self.assertEqual(source, case['input'])
                self.assertFalse(result['release_approved'])
                self.assertEqual(result['status'], 'BLOCKED' if any(f['severity']=='error' for f in result['findings']) else 'REVIEW_REQUIRED' if result['findings'] else 'CHECKS_CLEAR')

    def test_fingerprint_changes_after_edit(self):
        source = copy.deepcopy(CASES[-1]['input'])
        before = review(source)['input_sha256']
        source['text'] += ' Nouveau contenu.'
        self.assertNotEqual(before, review(source)['input_sha256'])

    def test_missing_coverage_cannot_be_clear(self):
        result = review({'text':'Profil français.'})
        self.assertEqual(result['status'], 'REVIEW_REQUIRED')
        self.assertFalse(result['coverage']['structured_experiences'])

    def test_invalid_input(self):
        for value in (None, {}, {'text':4}, {'text':'', 'experiences':[None]}, {'text':'','role_alignment_review':'yes'}):
            with self.subTest(value=value), self.assertRaises(ValueError):
                review(value)

    def test_date_validation(self):
        for value in ('13/2020', '2020-02-30', '0000', 'inconnue'):
            self.assertIsNone(date_bounds(value))
        self.assertIsNotNone(date_bounds('février 2020'))
        self.assertIsNotNone(date_bounds('2020-02-29'))

    def test_provenance(self):
        manifest = json.loads((ROOT/'reference_modules/french/sources.json').read_text())
        self.assertEqual(len(manifest['sources']), 4)
        self.assertFalse(manifest['avif_included'])
        self.assertTrue(all(not s['candidate_evidence'] for s in manifest['sources']))
        guide = next(s for s in manifest['sources'] if s['kind']=='writing_reference')
        self.assertIn('2017', guide['limitations'][0])
        self.assertIn('UK', guide['limitations'][0])

    def test_cli(self):
        result=subprocess.run([sys.executable,'-m','career_os.french_review','--input',str(ROOT/'tests/fixtures/french/example-input.json')],cwd=ROOT,capture_output=True,text=True)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(json.loads(result.stdout)['status'],'CHECKS_CLEAR')

if __name__ == '__main__':
    unittest.main()
