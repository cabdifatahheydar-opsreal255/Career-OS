import unittest
from career_os.cover_letter import resolve_cover_letter_styles
from career_os.packets import make_packet


class CoverLetterStyleTests(unittest.TestCase):
    def test_build_packet_requires_both_alternatives_without_selecting_one(self):
        state = {"application_id": "fictional", "artifacts": {"cover_letter": "chosen.txt"}}
        packet = make_packet("build-cover-letter", state, {})
        self.assertEqual([s["id"] for s in packet["cover_letter_styles"]], ["evidence_led", "get_job_done"])
        self.assertEqual(state["artifacts"]["cover_letter"], "chosen.txt")
        self.assertTrue(packet["cover_letter_delivery"]["register_only_user_selected_variant"])
        self.assertEqual(packet["cover_letter_delivery"]["get_job_done_numbered_questions"], 3)

    def test_explicit_style_and_legacy_alias_produce_one_variant(self):
        for selected in ("get_job_done", "direct_questions"):
            packet = make_packet("build-cover-letter", {}, {"cover_letter_style": selected})
            self.assertEqual([s["id"] for s in packet["cover_letter_styles"]], ["get_job_done"])
        self.assertEqual(resolve_cover_letter_styles("evidence_led")[0]["id"], "evidence_led")

    def test_unknown_style_does_not_silently_fall_back(self):
        with self.assertRaises(ValueError):
            resolve_cover_letter_styles("unrecognized")

    def test_style_specific_review_units_and_current_guide(self):
        packet = make_packet("build-cover-letter", {}, {})
        self.assertEqual(packet["cover_letter_styles"][1]["opening_review_unit"], "introduction_and_question_1")
        self.assertIn("Read docs/COVER-LETTER-STYLES.md", packet["rules"])
        self.assertIn("admissions", packet["cover_letter_delivery"]["university_context"])

    def test_no_pair_delivery_on_unrelated_commands(self):
        self.assertNotIn("cover_letter_styles", make_packet("build-cv", {}, {}))


if __name__ == "__main__":
    unittest.main()
