"""Config-driven emotional-safety, bittersweet escalation, and peer-feedback guardrails."""

from __future__ import annotations

from functools import lru_cache
import json
from pathlib import Path
import re
from typing import Any

from saudade.models import MemoryInput, PeerFeedbackResult, SafetyResult, WorldSpec

DEFAULT_CONFIG_PATH = Path(__file__).with_name("guardrails_config.json")


@lru_cache(maxsize=4)
def _load_config_cached(path_str: str) -> dict[str, Any]:
    return json.loads(Path(path_str).read_text(encoding="utf-8"))


def load_guardrails_config(config_path: Path | str | None = None) -> dict[str, Any]:
    """Load guardrail rules from a JSON config file (workshop-configurable)."""
    resolved = Path(config_path) if config_path is not None else DEFAULT_CONFIG_PATH
    return _load_config_cached(str(resolved.resolve()))


def _match_terms(text: str, terms: list[str] | tuple[str, ...]) -> list[str]:
    lowered = text.lower()
    matches: list[str] = []
    for term in terms:
        if re.search(rf"\b{re.escape(term.lower())}\b", lowered):
            matches.append(term)
    return matches


def evaluate_text_safety(
    text: str,
    *,
    admin_override: bool = False,
    config_path: Path | str | None = None,
) -> SafetyResult:
    """Evaluate text using configurable blocked, soft-review, and bittersweet-context rules."""
    cfg = load_guardrails_config(config_path)
    gentle_redirect = cfg["gentle_redirect"]

    if not text or not text.strip():
        return SafetyResult(
            safe=False,
            status="blocked",
            reason="Empty memory description.",
            gentle_redirect=gentle_redirect,
        )

    blocked_categories: dict[str, list[str]] = cfg.get("blocked_categories", {})
    blocked_hits: list[str] = []
    hit_categories: list[str] = []
    for category, terms in blocked_categories.items():
        hits = _match_terms(text, terms)
        if hits:
            blocked_hits.extend(hits)
            hit_categories.append(category)

    if blocked_hits:
        return SafetyResult(
            safe=False,
            status="blocked",
            flagged_terms=blocked_hits,
            reason=(
                "Detected themes incompatible with a safe, uplifting workshop "
                f"({', '.join(hit_categories)})."
            ),
            gentle_redirect=gentle_redirect,
        )

    soft_hits = _match_terms(text, cfg.get("soft_review_terms", []))
    if soft_hits:
        if admin_override:
            return SafetyResult(
                safe=True,
                status="pass",
                needs_moderator_review=False,
                admin_override_applied=True,
                flagged_terms=soft_hits,
                reason="Approved via workshop moderator admin override.",
            )

        context_hits = _match_terms(text, cfg.get("bittersweet_context_hints", []))
        if context_hits:
            # Allow warm/bittersweet nostalgia in-session while quietly escalating in background
            return SafetyResult(
                safe=True,
                status="escalate_to_moderator",
                needs_moderator_review=True,
                flagged_terms=soft_hits,
                reason=cfg.get(
                    "moderator_note",
                    "Bittersweet memory escalated for background moderator review.",
                ),
            )

        return SafetyResult(
            safe=False,
            status="escalate_to_moderator",
            needs_moderator_review=True,
            flagged_terms=soft_hits,
            reason="Borderline themes detected without positive context; requires moderator vetting.",
            gentle_redirect=gentle_redirect,
        )

    return SafetyResult(safe=True, status="pass")


def evaluate_happy_place_safety(
    memory_input: MemoryInput,
    *,
    config_path: Path | str | None = None,
) -> SafetyResult:
    """Verify all user-provided elicitation fields using the configurable guardrail rules."""
    cfg = load_guardrails_config(config_path)
    if not memory_input.story or not memory_input.story.strip():
        return SafetyResult(
            safe=False,
            status="blocked",
            reason="Empty memory description.",
            gentle_redirect=cfg["gentle_redirect"],
        )

    parts = [
        memory_input.place_name,
        memory_input.story,
        *memory_input.sensory_cues,
        *memory_input.requested_landmarks,
        *(f"{a.title} {a.caption}" for a in memory_input.artifacts),
    ]
    combined = " ".join(part for part in parts if part)
    return evaluate_text_safety(
        combined,
        admin_override=memory_input.admin_override,
        config_path=config_path,
    )


def evaluate_world_spec_safety(
    spec: WorldSpec,
    *,
    admin_override: bool = False,
    config_path: Path | str | None = None,
) -> SafetyResult:
    """Re-verify every text field inside a compiled WorldSpec before rendering/export."""
    parts = [spec.title, spec.subtitle, *spec.sensory_cues]
    for lm in spec.landmarks:
        parts.extend([lm.name, lm.memory.title, lm.memory.caption, lm.memory.greeting])
    for art in spec.artifacts:
        parts.extend([art.get("title", ""), art.get("caption", "")])
    return evaluate_text_safety(
        " ".join(p for p in parts if p),
        admin_override=admin_override,
        config_path=config_path,
    )


def evaluate_peer_feedback(
    feedback_text: str,
    *,
    config_path: Path | str | None = None,
) -> PeerFeedbackResult:
    """Ensure workshop peer evaluations remain appreciative and constructive (Outcome #3)."""
    cfg = load_guardrails_config(config_path)
    peer_cfg = cfg.get("peer_feedback", {})
    guidance = peer_cfg.get(
        "guidance",
        "Please keep peer feedback appreciative and constructive.",
    )
    min_words = int(peer_cfg.get("min_words", 4))

    cleaned = (feedback_text or "").strip()
    if len(cleaned.split()) < min_words:
        return PeerFeedbackResult(
            constructive=False,
            reason=f"Peer review is too brief (minimum {min_words} words).",
            guidance=guidance,
        )

    dismissive_hits = _match_terms(cleaned, peer_cfg.get("dismissive_terms", []))
    if dismissive_hits:
        return PeerFeedbackResult(
            constructive=False,
            flagged_terms=dismissive_hits,
            reason="Detected dismissive wording incompatible with workshop peer review.",
            guidance=guidance,
        )

    return PeerFeedbackResult(constructive=True)
