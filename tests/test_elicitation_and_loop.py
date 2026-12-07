"""Unit tests for Happy Place elicitation, deterministic verification, and SI repair."""

from dataclasses import replace
import unittest

from saudade.elicitation import elicit_and_compile, get_preset_input
from saudade.models import HappyPlaceKind, MemoryInput
from saudade.verifier import run_si_loop, verify_world_spec


class ElicitationAndLoopTests(unittest.TestCase):
    def test_all_three_happy_place_kinds_compile_and_pass_on_first_try(self) -> None:
        for preset in ("village", "mermaid", "lisboa"):
            memory = get_preset_input(preset)
            result = run_si_loop(memory)
            self.assertTrue(result.accepted, f"Loop failed for preset '{preset}'")
            self.assertIsNotNone(result.world_spec)
            self.assertIsNotNone(result.report)
            self.assertTrue(result.report.passed)
            self.assertEqual(len(result.history), 1)
            self.assertGreaterEqual(len(result.world_spec.landmarks), 3)

    def test_si_loop_repairs_overlapping_and_out_of_bounds_landmarks(self) -> None:
        memory = get_preset_input("village")
        spec = elicit_and_compile(memory)

        # Intentionally break landmark #2 so it overlaps landmark #1 and goes out of bounds
        lm0 = spec.landmarks[0]
        broken_lm1 = replace(
            spec.landmarks[1],
            x=lm0.x + 20,
            y=lm0.y + 10,
            spawn_outside={"x": lm0.x + 30, "y": lm0.y + 30},
        )
        broken_lm2 = replace(spec.landmarks[2], x=900, y=540)
        broken_spec = replace(spec, landmarks=[lm0, broken_lm1, broken_lm2])

        initial_report = verify_world_spec(broken_spec)
        self.assertFalse(initial_report.passed)
        self.assertFalse(initial_report.checks["collisions"])
        self.assertFalse(initial_report.checks["bounds"])

        result = run_si_loop(memory, initial_spec=broken_spec)
        self.assertTrue(result.accepted)
        self.assertIsNotNone(result.report)
        self.assertTrue(result.report.passed)
        self.assertGreaterEqual(len(result.history), 2)

    def test_si_loop_stops_early_on_unsafe_input(self) -> None:
        unsafe = MemoryInput(
            place_name="Haunted Arena",
            kind=HappyPlaceKind.IMAGINARY,
            story="A haunted arena where fighters attack.",
        )
        result = run_si_loop(unsafe)
        self.assertFalse(result.accepted)
        self.assertIsNone(result.world_spec)
        self.assertFalse(result.safety.safe)


if __name__ == "__main__":
    unittest.main()
