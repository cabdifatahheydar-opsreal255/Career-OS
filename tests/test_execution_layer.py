import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from career_os.cli import _app_root, validate_application_id
from career_os.vacancy import fetch_url


class ExecutionLayerTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, "-m", "career_os", *args],
            text=True,
            capture_output=True,
            check=False,
        )

    def new_app(self, td):
        result = self.run_cli(
            "--workspace", td,
            "new-application",
            "--id", "demo",
            "--job-title", "Data Analyst",
            "--employer", "Example Org",
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_new_application_and_status(self):
        with tempfile.TemporaryDirectory() as td:
            self.new_app(td)
            state = Path(td) / "applications" / "demo" / "state.json"
            self.assertTrue(state.exists())
            data = json.loads(state.read_text(encoding="utf-8"))
            self.assertEqual(data["current_stage"], "INTAKE")
            self.assertFalse(data["submission_authorized"])

    def test_ingest_evidence_and_planner(self):
        with tempfile.TemporaryDirectory() as td:
            self.new_app(td)
            evidence = Path(td) / "evidence.json"
            evidence.write_text(json.dumps({
                "claims": [
                    {"claim_id": "C1", "statement": "Uses Excel", "status": "VERIFIED"}
                ],
                "supported_terms": ["Excel"]
            }), encoding="utf-8")
            result = self.run_cli(
                "--workspace", td,
                "ingest-evidence",
                "--id", "demo",
                "--source", str(evidence),
            )
            self.assertEqual(result.returncode, 0, result.stderr)

            result = self.run_cli(
                "--workspace", td,
                "run-application",
                "--id", "demo",
                "--create-packet",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            action = json.loads(result.stdout)
            self.assertEqual(action["command"], "verify-evidence")
            self.assertIn("packet", action)

    def test_score_fit(self):
        with tempfile.TemporaryDirectory() as td:
            self.new_app(td)
            vacancy = Path(td) / "vacancy.json"
            vacancy.write_text(json.dumps({
                "job_title": "Data Analyst",
                "requirements": [
                    {
                        "requirement_id": "R1",
                        "text": "Excel",
                        "importance": "CRITICAL",
                        "explicitness": "REQUIRED",
                        "terms": ["Excel"],
                        "match_class": "DIRECT_STRONG",
                        "evidence_claim_ids": ["C1"]
                    },
                    {
                        "requirement_id": "R2",
                        "text": "SQL",
                        "importance": "HIGH",
                        "explicitness": "PREFERRED",
                        "terms": ["SQL"],
                        "match_class": "BRIDGE_MODERATE",
                        "evidence_claim_ids": ["C2"]
                    }
                ]
            }), encoding="utf-8")
            result = self.run_cli(
                "--workspace", td,
                "ingest-vacancy",
                "--id", "demo",
                "--source", str(vacancy),
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            result = self.run_cli(
                "--workspace", td,
                "score-fit",
                "--id", "demo",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertTrue(report["complete"])
            self.assertGreater(report["fit_score"], 70)

    def test_ats_scoring_on_text_artifact(self):
        with tempfile.TemporaryDirectory() as td:
            self.new_app(td)
            evidence = Path(td) / "evidence.json"
            evidence.write_text(json.dumps({
                "claims": [],
                "supported_terms": ["Excel", "SQL", "data analysis"]
            }), encoding="utf-8")
            self.run_cli("--workspace", td, "ingest-evidence", "--id", "demo", "--source", str(evidence))

            vacancy = Path(td) / "vacancy.json"
            vacancy.write_text(json.dumps({
                "job_title": "Data Analyst",
                "ats_terms": ["Excel", "SQL", "data analysis"],
                "requirements": [
                    {
                        "requirement_id": "R1",
                        "text": "Excel and SQL",
                        "importance": "CRITICAL",
                        "explicitness": "REQUIRED",
                        "terms": ["Excel", "SQL"],
                        "match_class": "DIRECT_STRONG"
                    }
                ]
            }), encoding="utf-8")
            self.run_cli("--workspace", td, "ingest-vacancy", "--id", "demo", "--source", str(vacancy))

            cv = Path(td) / "cv.txt"
            cv.write_text(
                "Name Example | +33123456789 | example@example.com\n"
                "Data Analyst\nProfessional Profile\nData analysis using Excel and SQL.\n"
                "Professional Experience\nJan 2024 - Jan 2025\n"
                "Education\nSkills\nExcel SQL data analysis\nLanguages\nEnglish\n",
                encoding="utf-8",
            )
            result = self.run_cli(
                "--workspace", td,
                "run-ats",
                "--id", "demo",
                "--artifact", str(cv),
                "--target", "80",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertGreaterEqual(report["ats_retrievability_score"], 80)

    def test_compare_versions_blocks_lost_protected_evidence(self):
        with tempfile.TemporaryDirectory() as td:
            self.new_app(td)
            old = Path(td) / "old.txt"
            new = Path(td) / "new.txt"
            inv = Path(td) / "inventory.json"
            old.write_text("MUAC screening\nFeb 2026 - Aug 2026", encoding="utf-8")
            new.write_text("Nutrition support\nFeb 2026 - Aug 2026", encoding="utf-8")
            inv.write_text(json.dumps({"protected_phrases": ["MUAC screening"]}), encoding="utf-8")
            result = self.run_cli(
                "--workspace", td,
                "compare-versions",
                "--id", "demo",
                "--old", str(old),
                "--new", str(new),
                "--inventory", str(inv),
            )
            self.assertEqual(result.returncode, 2)
            report = json.loads(result.stdout)
            self.assertEqual(report["gate_status"], "BLOCKED")

    def test_set_gate(self):
        with tempfile.TemporaryDirectory() as td:
            self.new_app(td)
            result = self.run_cli(
                "--workspace", td,
                "set-gate",
                "--id", "demo",
                "--gate", "evidence_integrity",
                "--status", "PASS",
                "--notes", "Fixture evidence passed.",
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            state = Path(td) / "applications" / "demo" / "state.json"
            data = json.loads(state.read_text(encoding="utf-8"))
            self.assertEqual(data["gates"]["evidence_integrity"]["status"], "PASS")

    def test_final_release_blocks_without_gates(self):
        with tempfile.TemporaryDirectory() as td:
            self.new_app(td)
            result = self.run_cli("--workspace", td, "final-release", "--id", "demo")
            self.assertEqual(result.returncode, 2)
            self.assertIn("BLOCKED", result.stdout)

    def test_application_id_validation_and_path_containment(self):
        self.assertEqual(validate_application_id("role-2026_v2.1"), "role-2026_v2.1")
        for invalid in ("..", ".", "../escape", "/tmp/escape", "nested/name", "nested\\\\name", ""):
            with self.subTest(application_id=invalid):
                with self.assertRaises(ValueError):
                    validate_application_id(invalid)

        with tempfile.TemporaryDirectory() as td:
            workspace = Path(td)
            expected = (workspace / "applications" / "role-1").resolve()
            self.assertEqual(_app_root(workspace, "role-1"), expected)

    def test_application_path_rejects_symlink_escape(self):
        with tempfile.TemporaryDirectory() as td:
            workspace = Path(td) / "workspace"
            outside = Path(td) / "outside"
            (workspace / "applications").mkdir(parents=True)
            outside.mkdir()
            (workspace / "applications" / "demo").symlink_to(outside, target_is_directory=True)
            with self.assertRaises(ValueError):
                _app_root(workspace, "demo")

    def test_applications_directory_rejects_symlink_escape(self):
        with tempfile.TemporaryDirectory() as td:
            workspace = Path(td) / "workspace"
            outside = Path(td) / "outside"
            workspace.mkdir()
            outside.mkdir()
            (workspace / "applications").symlink_to(outside, target_is_directory=True)
            with self.assertRaises(ValueError):
                _app_root(workspace, "demo")

    def test_html_to_text_preserves_paragraph_separation(self):
        from career_os.vacancy import html_to_text

        self.assertEqual(html_to_text("<p>First</p><p>Second</p>"), "First\n\nSecond")
        self.assertEqual(
            html_to_text("<p>First</p><p>Second</p><p>Third</p>"),
            "First\n\nSecond\n\nThird",
        )
        self.assertIn("First world", html_to_text("<p>First <strong>world</strong></p>"))

    def test_fetch_vacancy_rejects_non_http_schemes_and_credentials(self):
        for url in (
            "file:///etc/passwd",
            "ftp://example.com/job",
            "http://user:password@example.com/job",
            "http://example.com:8080/job",
        ):
            with self.subTest(url=url):
                with self.assertRaises(ValueError):
                    fetch_url(url)

    @patch("career_os.vacancy.socket.getaddrinfo")
    def test_fetch_vacancy_rejects_private_dns_resolution(self, getaddrinfo):
        getaddrinfo.return_value = [
            (2, 1, 6, "", ("10.0.0.8", 80))
        ]
        with self.assertRaisesRegex(ValueError, "non-public"):
            fetch_url("http://jobs.example.test/opening")

    @patch("career_os.vacancy._request_once")
    @patch("career_os.vacancy.socket.getaddrinfo")
    def test_fetch_vacancy_revalidates_redirect_destination(self, getaddrinfo, request_once):
        getaddrinfo.side_effect = [
            [(2, 1, 6, "", ("93.184.216.34", 80))],
            [(2, 1, 6, "", ("127.0.0.1", 80))],
        ]
        request_once.return_value = (302, "http://internal.example.test/private", b"", "utf-8")
        with self.assertRaisesRegex(ValueError, "non-public"):
            fetch_url("http://jobs.example.test/opening")
        request_once.assert_called_once()

    @patch("career_os.vacancy._request_once")
    @patch("career_os.vacancy.socket.getaddrinfo")
    def test_fetch_vacancy_enforces_response_size_limit(self, getaddrinfo, request_once):
        getaddrinfo.return_value = [(2, 1, 6, "", ("93.184.216.34", 80))]
        request_once.return_value = (200, None, b"x" * (2 * 1024 * 1024 + 1), "utf-8")
        with self.assertRaisesRegex(ValueError, "2 MiB"):
            fetch_url("http://jobs.example.test/opening")

    @patch("career_os.vacancy._request_once")
    @patch("career_os.vacancy.socket.getaddrinfo")
    def test_fetch_vacancy_enforces_redirect_limit(self, getaddrinfo, request_once):
        getaddrinfo.return_value = [(2, 1, 6, "", ("93.184.216.34", 80))]
        request_once.return_value = (302, "/next", b"", "utf-8")
        with self.assertRaisesRegex(ValueError, "redirect limit"):
            fetch_url("http://jobs.example.test/opening")
        self.assertEqual(request_once.call_count, 6)


if __name__ == "__main__":
    unittest.main()
