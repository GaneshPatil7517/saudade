"""Unit tests for Saudade's configurable guardrails, bittersweet escalation, and peer review."""

import json
from pathlib import Path
import tempfile
import unittest

from saudade.elicitation import elicit_and_compile, get_preset_input
from saudade.guardrails import (
    evaluate_happy_place_safety,
    evaluate_peer_feedback,
    evaluate_text_safety,
    evaluate_world_spec_safety,
)
from saudade.models import HappyPlaceKind, MemoryInput


class GuardrailTests(unittest.TestCase):
    def test_uplifting_presets_pass_safety_guardrail(self) -> None:
        for preset in ("village", "mermaid", "lisboa"):
            memory = get_preset_input(preset)
            result = evaluate_happy_place_safety(memory)
            self.assertTrue(result.safe, f"Expected preset '{preset}' to be safe")
            self.assertEqual(result.flagged_terms, [])

    def test_bittersweet_nostalgia_is_allowed_and_escalated_not_blocked(self) -> None:
        bittersweet = MemoryInput(
            place_name="Grandfather's Tea Stall",
            kind=HappyPlaceKind.PERSONAL_UNMAPPED,
            story=(
                "I really miss my grandfather like we used to fight the winter wind "
                "every Sunday morning to get hot tea at his corner stall before he passed away."
            ),
        )
        result = evaluate_happy_place_safety(bittersweet)
        self.assertTrue(result.safe)
        self.assertEqual(result.status, "escalate_to_moderator")
        self.assertTrue(result.needs_moderator_review)

    def test_admin_override_approves_borderline_soft_review_prompt(self) -> None:
        borderline = MemoryInput(
            place_name="Old Corner Tavern",
            kind=HappyPlaceKind.REAL_PLACE,
            story="Playing chess with friends near the old bar.",
            admin_override=True,
        )
        result = evaluate_happy_place_safety(borderline)
        self.assertTrue(result.safe)
        self.assertTrue(result.admin_override_applied)
        self.assertEqual(result.status, "pass")

    def test_custom_config_file_controls_guardrails_without_code_changes(self) -> None:
        custom_cfg = {
            "version": "test",
            "blocked_categories": {"custom_block": ["forbiddenword"]},
            "soft_review_terms": [],
            "bittersweet_context_hints": [],
            "gentle_redirect": "Custom gentle redirect.",
            "peer_feedback": {
                "min_words": 2,
                "dismissive_terms": ["bad"],
                "guidance": "Be kind.",
            },
        }
        with tempfile.TemporaryDirectory() as tmpdir:
            cfg_path = Path(tmpdir) / "custom_guardrails.json"
            cfg_path.write_text(json.dumps(custom_cfg), encoding="utf-8")

            blocked = evaluate_text_safety("A story with forbiddenword.", config_path=cfg_path)
            self.assertFalse(blocked.safe)
            self.assertEqual(blocked.gentle_redirect, "Custom gentle redirect.")

            allowed = evaluate_text_safety("A peaceful garden.", config_path=cfg_path)
            self.assertTrue(allowed.safe)

    def test_violent_memory_is_blocked_with_gentle_redirect(self) -> None:
        unsafe_input = MemoryInput(
            place_name="Dark Battlefield",
            kind=HappyPlaceKind.IMAGINARY,
            story="A war scene with weapons and fighting.",
        )
        result = evaluate_happy_place_safety(unsafe_input)
        self.assertFalse(result.safe)
        self.assertEqual(result.status, "blocked")
        self.assertIn("war", result.flagged_terms)
        self.assertIn("happy place", result.gentle_redirect.lower())

    def test_empty_story_requests_happy_place_input(self) -> None:
        empty_input = MemoryInput(
            place_name="Quiet Spot",
            kind=HappyPlaceKind.PERSONAL_UNMAPPED,
            story="   ",
        )
        result = evaluate_happy_place_safety(empty_input)
        self.assertFalse(result.safe)
        self.assertTrue(bool(result.gentle_redirect))

    def test_compiled_world_spec_is_reverified(self) -> None:
        memory = get_preset_input("village")
        spec = elicit_and_compile(memory)
        self.assertTrue(evaluate_world_spec_safety(spec).safe)

    def test_peer_feedback_guardrail_checks_constructiveness(self) -> None:
        good = evaluate_peer_feedback(
            "I loved walking under the mango tree and reading the warm tea memory!"
        )
        self.assertTrue(good.constructive)

        dismissive = evaluate_peer_feedback("This game is ugly and boring.")
        self.assertFalse(dismissive.constructive)
        self.assertIn("ugly", dismissive.flagged_terms)

        too_short = evaluate_peer_feedback("Nice.")
        self.assertFalse(too_short.constructive)


if __name__ == "__main__":
    unittest.main()
