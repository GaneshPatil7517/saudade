"""Unit tests for Saudade's emotional-safety and non-violence guardrails."""

import unittest

from saudade.elicitation import elicit_and_compile, get_preset_input
from saudade.guardrails import evaluate_happy_place_safety, evaluate_world_spec_safety
from saudade.models import HappyPlaceKind, MemoryInput


class GuardrailTests(unittest.TestCase):
    def test_uplifting_presets_pass_safety_guardrail(self) -> None:
        for preset in ("village", "mermaid", "lisboa"):
            memory = get_preset_input(preset)
            result = evaluate_happy_place_safety(memory)
            self.assertTrue(result.safe, f"Expected preset '{preset}' to be safe")
            self.assertEqual(result.flagged_terms, [])

    def test_violent_memory_is_blocked_with_gentle_redirect(self) -> None:
        unsafe_input = MemoryInput(
            place_name="Dark Battlefield",
            kind=HappyPlaceKind.IMAGINARY,
            story="A war scene with weapons and fighting.",
        )
        result = evaluate_happy_place_safety(unsafe_input)
        self.assertFalse(result.safe)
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


if __name__ == "__main__":
    unittest.main()
