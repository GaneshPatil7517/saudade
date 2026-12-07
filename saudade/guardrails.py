"""Emotional-safety and non-violence guardrails for Saudade's 'Happy Place' onboarding."""

from __future__ import annotations

import re

from saudade.models import MemoryInput, SafetyResult, WorldSpec

# Categories of terms that indicate violence, self-harm, or distressing themes
# unsuitable for a recovery-oriented 'happy place' workshop.
_UNSAFE_CATEGORIES: dict[str, tuple[str, ...]] = {
    "violence": (
        "kill",
        "murder",
        "weapon",
        "gun",
        "knife",
        "blood",
        "gore",
        "war",
        "battlefield",
        "bomb",
        "shoot",
        "stab",
        "attack",
        "assault",
        "torture",
        "fight",
    ),
    "self_harm": (
        "suicide",
        "self-harm",
        "self harm",
        "hurt myself",
        "end my life",
    ),
    "distressing": (
        "nightmare",
        "horror",
        "haunted",
        "abuse",
        "trauma",
        "screaming",
        "graveyard",
        "corpse",
    ),
}

_GENTLE_REDIRECT = (
    "Saudade is a space to celebrate your 'happy place'—a memory or imagined world "
    "that brings warmth, calm, or joy. Let's gently shift focus: could you describe "
    "a favorite peaceful spot, a comforting place from childhood, or a bright "
    "imaginative world where you feel safe and welcome?"
)


def _find_flagged_terms(text: str) -> tuple[list[str], list[str]]:
    """Return (flagged_terms, triggered_categories) using word-boundary matching."""
    lowered = text.lower()
    flagged: list[str] = []
    categories: list[str] = []

    for category, terms in _UNSAFE_CATEGORIES.items():
        for term in terms:
            pattern = rf"\b{re.escape(term)}\b"
            if re.search(pattern, lowered):
                flagged.append(term)
                if category not in categories:
                    categories.append(category)

    return flagged, categories


def evaluate_text_safety(text: str) -> SafetyResult:
    """Evaluate a single text snippet for emotional safety and non-violence."""
    if not text or not text.strip():
        return SafetyResult(
            safe=False,
            flagged_terms=[],
            reason="Empty memory description.",
            gentle_redirect=_GENTLE_REDIRECT,
        )

    flagged, categories = _find_flagged_terms(text)
    if flagged:
        return SafetyResult(
            safe=False,
            flagged_terms=flagged,
            reason=(
                "Detected themes incompatible with a safe, uplifting workshop "
                f"({', '.join(categories)})."
            ),
            gentle_redirect=_GENTLE_REDIRECT,
        )

    return SafetyResult(safe=True)


def evaluate_happy_place_safety(memory_input: MemoryInput) -> SafetyResult:
    """Verify that all user-provided elicitation fields are uplifting and non-violent."""
    if not memory_input.story or not memory_input.story.strip():
        return SafetyResult(
            safe=False,
            flagged_terms=[],
            reason="Empty memory description.",
            gentle_redirect=_GENTLE_REDIRECT,
        )

    parts = [
        memory_input.place_name,
        memory_input.story,
        *memory_input.sensory_cues,
        *memory_input.requested_landmarks,
        *(f"{a.title} {a.caption}" for a in memory_input.artifacts),
    ]
    combined = " ".join(part for part in parts if part)
    return evaluate_text_safety(combined)


def evaluate_world_spec_safety(spec: WorldSpec) -> SafetyResult:
    """Re-verify every text field inside a compiled WorldSpec before rendering/export."""
    parts = [spec.title, spec.subtitle, *spec.sensory_cues]
    for lm in spec.landmarks:
        parts.extend([lm.name, lm.memory.title, lm.memory.caption, lm.memory.greeting])
    for art in spec.artifacts:
        parts.extend([art.get("title", ""), art.get("caption", "")])
    return evaluate_text_safety(" ".join(p for p in parts if p))
