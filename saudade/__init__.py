"""Saudade: SI Loop Engineering platform for co-creating personalized precision games."""

from saudade.elicitation import elicit_and_compile, get_preset_input
from saudade.guardrails import evaluate_happy_place_safety
from saudade.models import (
    HappyPlaceKind,
    InteriorTheme,
    LandmarkSpec,
    LoopIteration,
    LoopResult,
    MemoryArtifact,
    MemoryInput,
    MemoryNode,
    SafetyResult,
    VerificationIssue,
    VerificationReport,
    WorldSpec,
)
from saudade.verifier import run_si_loop, verify_world_spec

__all__ = [
    "HappyPlaceKind",
    "InteriorTheme",
    "LandmarkSpec",
    "LoopIteration",
    "LoopResult",
    "MemoryArtifact",
    "MemoryInput",
    "MemoryNode",
    "SafetyResult",
    "VerificationIssue",
    "VerificationReport",
    "WorldSpec",
    "elicit_and_compile",
    "evaluate_happy_place_safety",
    "get_preset_input",
    "run_si_loop",
    "verify_world_spec",
]
