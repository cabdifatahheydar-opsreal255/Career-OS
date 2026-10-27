"""Structural release guardrails; NOT a secret scanner or actual runtime compatibility test."""
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
ENTRYPOINTS=[
    "AGENTS.md","CLAUDE.md","GEMINI.md",
    ".github/copilot-instructions.md",".cursor/rules/career-os.mdc",
    "AI-ENTRYPOINT.md","SYSTEM.md","PRIVACY.md","SECURITY.md"
]

class CareerSafetySmoke(unittest.TestCase):
    def test_adapters_exist(self):
        for path in ENTRYPOINTS:
            with self.subTest(path=path):
                self.assertTrue((ROOT/path).is_file(),path)

    def test_sixteen_specialists_remain(self):
        files=list((ROOT/"agents").glob("[0-9][0-9]-*.md"))
        self.assertEqual(16,len(files))
        self.assertEqual(16,len(list((ROOT/"skills").glob("*/SKILL.md")))-1)

    def test_public_export_requires_separate_sanitization(self):
        t=(ROOT/"docs/PUBLIC-SAFE-EXPORT-PLAN.md").read_text(encoding="utf-8")
        for marker in ("allowlist","reference_documents/","approval","Git-history"):
            self.assertIn(marker,t)
        self.assertIn("private",(ROOT/"PRIVACY.md").read_text(encoding="utf-8").lower())

if __name__=="__main__":
    unittest.main()
