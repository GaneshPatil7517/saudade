"""Unit tests for Happy Place elicitation, provenance locks, verification, and SI repair."""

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

    def test_provenance_distinguishes_participant_and_factory_landmarks(self) -> None:
        memory = MemoryInput(
            place_name="Grandmother's Lane",
            kind=HappyPlaceKind.PERSONAL_UNMAPPED,
            story="Warm morning walks to get fresh bread.",
            pinned_landmarks={"Grandmother's House": {"x": 120, "y": 70}},
        )
        spec = elicit_and_compile(memory)
        house = spec.landmarks[0]
        self.assertEqual(house.name, "Grandmother's House")
        self.assertEqual(house.provenance, "participant")
        self.assertTrue(house.locked)

        suggested = spec.landmarks[1]
        self.assertEqual(suggested.provenance, "factory_suggested")
        self.assertFalse(suggested.locked)

    def test_si_loop_repairs_movable_landmarks_without_moving_locked_ones(self) -> None:
        memory = MemoryInput(
            place_name="Grandmother's Lane",
            kind=HappyPlaceKind.PERSONAL_UNMAPPED,
            story="Warm morning walks to get fresh bread.",
            pinned_landmarks={"Grandmother's House": {"x": 120, "y": 70}},
        )
        spec = elicit_and_compile(memory)

        # Move factory-suggested landmark #1 so it overlaps locked Grandmother's House
        locked_house = spec.landmarks[0]
        overlapping_suggested = replace(
            spec.landmarks[1],
            x=locked_house.x + 25,
            y=locked_house.y + 10,
        )
        broken_spec = replace(spec, landmarks=[locked_house, overlapping_suggested, spec.landmarks[2]])

        result = run_si_loop(memory, initial_spec=broken_spec)
        self.assertTrue(result.accepted)
        self.assertIsNotNone(result.world_spec)
        repaired_house = result.world_spec.landmarks[0]
        self.assertEqual((repaired_house.x, repaired_house.y), (120, 70))
        self.assertNotEqual((result.world_spec.landmarks[1].x, result.world_spec.landmarks[1].y), (145, 80))

    def test_si_loop_asks_participant_if_locked_landmarks_conflict(self) -> None:
        memory = MemoryInput(
            place_name="Overlapping Memories",
            kind=HappyPlaceKind.PERSONAL_UNMAPPED,
            story="Two favorite childhood spots placed right on top of each other.",
            pinned_landmarks={
                "House": {"x": 120, "y": 70},
                "Tea Stall": {"x": 140, "y": 80},
            },
        )
        result = run_si_loop(memory)
        self.assertFalse(result.accepted)
        self.assertTrue(result.needs_participant_input)
        self.assertIn("participant-locked", result.pending_question)

    def test_si_loop_repairs_overlapping_and_out_of_bounds_landmarks(self) -> None:
        memory = get_preset_input("village")
        spec = elicit_and_compile(memory)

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
            place_name="Dark Arena",
            kind=HappyPlaceKind.IMAGINARY,
            story="A battlefield where fighters kill and attack.",
        )
        result = run_si_loop(unsafe)
        self.assertFalse(result.accepted)
        self.assertIsNone(result.world_spec)
        self.assertFalse(result.safety.safe)


if __name__ == "__main__":
    unittest.main()
