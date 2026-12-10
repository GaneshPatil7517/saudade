"""Core data models for Saudade's memory elicitation, world spec, and SI loop."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any


class HappyPlaceKind(str, Enum):
    """Distinguishes mapped real places, personal unmapped places, and imaginary worlds."""

    REAL_PLACE = "real_place"
    PERSONAL_UNMAPPED = "personal_unmapped"
    IMAGINARY = "imaginary"


@dataclass(frozen=True)
class MemoryArtifact:
    """Optional digitized artifact (drawing, sketch, audio, or photo) inspired by DREAMS."""

    kind: str  # e.g., "sketch", "photo", "narration", "video", "story_note"
    title: str
    caption: str


@dataclass(frozen=True)
class MemoryInput:
    """Structured output of the guided 'happy place' workshop elicitation."""

    place_name: str
    kind: HappyPlaceKind
    story: str
    sensory_cues: list[str] = field(default_factory=list)
    requested_landmarks: list[str] = field(default_factory=list)
    artifacts: list[MemoryArtifact] = field(default_factory=list)
    creator_name: str = "Workshop Creator"
    pinned_landmarks: dict[str, dict[str, int]] = field(default_factory=dict)
    admin_override: bool = False


@dataclass(frozen=True)
class SafetyResult:
    """Result of configurable emotional-safety and non-violence guardrail evaluation."""

    safe: bool
    status: str = "pass"  # "pass" | "escalate_to_moderator" | "blocked"
    needs_moderator_review: bool = False
    admin_override_applied: bool = False
    flagged_terms: list[str] = field(default_factory=list)
    reason: str = ""
    gentle_redirect: str = ""


@dataclass(frozen=True)
class PeerFeedbackResult:
    """Result of guarded peer-evaluation check for workshop portfolio reviews."""

    constructive: bool
    flagged_terms: list[str] = field(default_factory=list)
    reason: str = ""
    guidance: str = ""


@dataclass(frozen=True)
class InteriorTheme:
    """Visual palette and layout for a landmark's enterable interior room."""

    floor_primary: str
    floor_secondary: str
    wall: str
    trim: str
    accent: str
    layout: str = "courtyard_room"


@dataclass(frozen=True)
class MemoryNode:
    """Interactive memory story attached to a landmark or world spot."""

    id: str
    title: str
    category: str
    caption: str
    greeting: str


@dataclass(frozen=True)
class LandmarkSpec:
    """Enterable landmark/building spec with provenance and participant lock metadata."""

    id: str
    name: str
    kind: str
    x: int
    y: int
    w: int
    h: int
    door_side: str  # "south" | "north" | "east" | "west"
    door_x: int
    door_y: int
    spawn_outside: dict[str, int]
    wall_color: str
    roof_color: str
    accent_color: str
    interior_theme: InteriorTheme
    memory: MemoryNode
    provenance: str = "factory_suggested"  # "participant" | "factory_suggested"
    locked: bool = False


@dataclass(frozen=True)
class WorldSpec:
    """Versioned JSON world specification consumed by the HTML5 Canvas runner."""

    schema_version: str
    title: str
    creator_name: str
    happy_place_kind: str
    subtitle: str
    world_width: int
    world_height: int
    interior_width: int
    interior_height: int
    ground_tint: str
    path_color: str
    accent_color: str
    player_spawn: dict[str, int]
    walkable_paths: list[dict[str, int]]
    landmarks: list[LandmarkSpec]
    sensory_cues: list[str] = field(default_factory=list)
    artifacts: list[dict[str, str]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        """Serialize the world spec to a JSON-compatible dictionary."""
        return asdict(self)


@dataclass(frozen=True)
class VerificationIssue:
    """Structured diagnostic produced by the deterministic world verifier."""

    code: str
    severity: str  # "error" | "warning"
    message: str
    target_id: str | None = None


@dataclass(frozen=True)
class VerificationReport:
    """Aggregated result of safety, bounds, collision, and reachability checks."""

    passed: bool
    checks: dict[str, bool]
    issues: list[VerificationIssue] = field(default_factory=list)


@dataclass(frozen=True)
class LoopIteration:
    """Single generate/repair -> verify trace entry for SI Loop observability."""

    iteration: int
    action: str
    passed: bool
    issue_codes: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class LoopResult:
    """Final output of the closed-loop SI elicitation, verification, and repair pipeline."""

    accepted: bool
    safety: SafetyResult
    world_spec: WorldSpec | None
    report: VerificationReport | None
    history: list[LoopIteration] = field(default_factory=list)
    needs_participant_input: bool = False
    pending_question: str = ""
