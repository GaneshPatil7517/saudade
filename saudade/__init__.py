"""Saudade: SI Loop Engineering platform for co-creating personalized precision games."""

from saudade.elicitation import elicit_and_compile, get_preset_input
from saudade.exporter import export_standalone_html
from saudade.guardrails import (
    evaluate_happy_place_safety,
    evaluate_peer_feedback,
    load_guardrails_config,
)
from saudade.models import (
    HappyPlaceKind,
    InteriorTheme,
    LandmarkSpec,
    LoopIteration,
    LoopResult,
    MemoryArtifact,
    MemoryInput,
    MemoryNode,
    PeerFeedbackResult,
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
    "PeerFeedbackResult",
    "SafetyResult",
    "VerificationIssue",
    "VerificationReport",
    "WorldSpec",
    "elicit_and_compile",
    "evaluate_happy_place_safety",
    "evaluate_peer_feedback",
    "export_standalone_html",
    "get_preset_input",
    "load_guardrails_config",
    "run_si_loop",
    "verify_world_spec",
]
