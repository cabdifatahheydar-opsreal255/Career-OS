import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from career_os import french_workflow
from career_os.cli import cmd_render_pdf
from career_os.planner import next_action

class FrenchWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.workspace=Path(self.temp.name); self.root=self.workspace/'applications/demo'
        result=self.cli('new-application','--id','demo','--job-title','Analyste','--employer','Fictive','--language','fr')
        self.assertEqual(result.returncode,0,result.stderr)
        self.source=self.workspace/'cv.txt'; self.source.write_text('Expériences professionnelles. Analyse de données et Excel.',encoding='utf-8')
    def cli(self,*args):
        return subprocess.run([sys.executable,'-m','career_os','--workspace',str(self.workspace),*args],capture_output=True,text=True)
    def state(self):
        return json.loads((self.root/'state.json').read_text())
    def register(self):
        r=self.cli('register-artifact','--id','demo','--kind','cv','--path',str(self.source)); self.assertEqual(r.returncode,0,r.stderr)
    def approve(self,notes='Chronology, claims, profile alignment and visual layout reviewed.'):
        return self.cli('set-gate','--id','demo','--gate','french_cv','--status','PASS','--notes',notes)
    def test_registration_and_human_review(self):
        self.register()
        self.assertTrue((self.root/'reports/french-cv.json').is_file())
        self.assertTrue((self.root/'packets/review-french-cv.json').is_file())
        self.assertFalse(french_workflow.review_is_current(self.state()))
        self.assertNotEqual(self.approve('').returncode,0)
        self.assertEqual(self.approve().returncode,0)
        self.assertTrue(french_workflow.review_is_current(self.state()))
    def test_errors_cannot_be_passed(self):
        self.source.write_text('Expérience 2029 à 2018. Logiciel 01.');self.register()
        self.assertEqual(self.state()['gates']['french_cv']['status'],'BLOCKED')
        self.assertNotEqual(self.approve().returncode,0)
    def test_release_blocks_in_place_edits(self):
        self.register();self.assertEqual(self.approve().returncode,0)
        state=self.state()
        for gate in ('evidence_integrity','chronology','eligibility','ats','human_voice','regression','cross_document','artifact_qa','success_gate'):
            state['gates'][gate]={'status':'PASS','notes':'Reviewed'}
        (self.root/'state.json').write_text(json.dumps(state))
        self.assertEqual(self.cli('final-release','--id','demo').returncode,0)
        Path(state['artifacts']['cv']).write_text('Changed CV content')
        self.assertEqual(self.cli('final-release','--id','demo').returncode,2)
        self.assertEqual(self.state()['release_status'],'RELEASE_BLOCKED')
    def test_replacement_invalidates_review(self):
        self.register();self.approve();self.register()
        self.assertFalse(french_workflow.review_is_current(self.state()))
        self.assertEqual(self.state()['release_status'],'NOT_READY')
    def test_export_invalidates_review(self):
        self.register();self.approve()
        output=self.workspace/'export.txt';output.write_text(self.source.read_text())
        with patch('career_os.cli.render_pdf',return_value=output):
            cmd_render_pdf(argparse.Namespace(workspace=str(self.workspace),id='demo',artifact=str(self.source),kind='cv'))
        self.assertFalse(french_workflow.review_is_current(self.state()))
    def test_empty_unsupported_missing(self):
        for suffix,content in (('.txt',''),('.avif','fake image'),('.docx','corrupt zip')):
            self.source=self.workspace/('empty'+suffix);self.source.write_text(content);self.register()
            self.assertEqual(self.state()['gates']['french_cv']['status'],'BLOCKED')
        Path(self.state()['artifacts']['cv']).unlink()
        self.assertNotEqual(self.approve().returncode,0)
    def test_planner_routes_review(self):
        self.register();state=self.state();state['gates']['evidence_integrity']={'status':'PASS'}
        for name in ('inputs/evidence.json','inputs/vacancy.json','inputs/positioning.json','reports/fit.json'):
            p=self.root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('{}')
        self.assertEqual(next_action(self.workspace,'demo',state)['command'],'review-french-cv')
    def test_docx_extraction(self):
        import zipfile
        self.source=self.workspace/'cv.docx'
        with zipfile.ZipFile(self.source,'w') as archive:
            archive.writestr('word/document.xml','<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>Logiciel 01</w:t></w:r></w:p></w:body></w:document>')
        self.register()
        report=json.loads((self.root/'reports/french-cv.json').read_text())
        self.assertIn('FR-PLACEHOLDER-01',[f['code'] for f in report['findings']])

    def test_command_and_state_schema(self):
        self.register();self.assertEqual(self.cli('review-french-cv','--id','demo').returncode,0)
        schema=json.loads((Path(__file__).resolve().parents[1]/'schema/application-state.schema.json').read_text())
        state=self.state()
        self.assertFalse(set(state)-set(schema["properties"]))
        self.assertIn(state["document_language"],schema["properties"]["document_language"]["enum"])
        self.assertTrue(set(schema["required"]).issubset(state))

if __name__=='__main__': unittest.main()
