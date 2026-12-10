"""Guided 'Happy Place' elicitation and JSON world-spec compiler for Saudade."""

from __future__ import annotations

import re

from saudade.models import (
    HappyPlaceKind,
    InteriorTheme,
    LandmarkSpec,
    MemoryArtifact,
    MemoryInput,
    MemoryNode,
    WorldSpec,
)

WORLD_WIDTH = 960
WORLD_HEIGHT = 600
INTERIOR_WIDTH = 760
INTERIOR_HEIGHT = 460

_PALETTES: dict[HappyPlaceKind, dict[str, str]] = {
    HappyPlaceKind.REAL_PLACE: {
        "ground_tint": "#ece6db",
        "path_color": "#d6cfc2",
        "accent_color": "#1b4d89",
        "wall_color": "#c96a4b",
        "roof_color": "#8f3d28",
        "floor_primary": "#dfd3c3",
        "floor_secondary": "#cbbba6",
    },
    HappyPlaceKind.PERSONAL_UNMAPPED: {
        "ground_tint": "#e9eedf",
        "path_color": "#d8c7a8",
        "accent_color": "#2f6f4e",
        "wall_color": "#d89a5b",
        "roof_color": "#8c4f2b",
        "floor_primary": "#e8dcc8",
        "floor_secondary": "#d4c2a3",
    },
    HappyPlaceKind.IMAGINARY: {
        "ground_tint": "#dff1f5",
        "path_color": "#bde3ec",
        "accent_color": "#0e7490",
        "wall_color": "#5b8fb9",
        "roof_color": "#3b5998",
        "floor_primary": "#e0f2fe",
        "floor_secondary": "#bae6fd",
    },
}

_DEFAULT_LANDMARKS: dict[HappyPlaceKind, list[str]] = {
    HappyPlaceKind.REAL_PLACE: [
        "Neighborhood Bakery",
        "Corner Bookshop",
        "Sunny Tram Plaza",
    ],
    HappyPlaceKind.PERSONAL_UNMAPPED: [
        "Grandparents' Courtyard",
        "Old Mango Tree Bench",
        "Warm Family Kitchen",
    ],
    HappyPlaceKind.IMAGINARY: [
        "Coral Pearl Pavilion",
        "Singing Shell Garden",
        "Starlight Tide Observatory",
    ],
}


def _slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return slug or "landmark"


def _infer_landmarks(memory_input: MemoryInput) -> list[tuple[str, str]]:
    """Return up to 5 (landmark_name, provenance) pairs from inputs and defaults."""
    entries: list[tuple[str, str]] = []
    seen: set[str] = set()

    for item in [*memory_input.pinned_landmarks.keys(), *memory_input.requested_landmarks]:
        cleaned = item.strip()
        if cleaned and cleaned not in seen:
            seen.add(cleaned)
            entries.append((cleaned, "participant"))

    for art in memory_input.artifacts:
        title = art.title.strip()
        if title and title not in seen:
            seen.add(title)
            entries.append((title, "participant"))

    for fallback in _DEFAULT_LANDMARKS[memory_input.kind]:
        if len(entries) >= 3:
            break
        if fallback not in seen:
            seen.add(fallback)
            entries.append((fallback, "factory_suggested"))

    return entries[:5]


def elicit_and_compile(memory_input: MemoryInput) -> WorldSpec:
    """Compile a guided MemoryInput into a versioned JSON WorldSpec with provenance."""
    palette = _PALETTES[memory_input.kind]
    landmark_entries = _infer_landmarks(memory_input)

    normalized_paths = [
        {"x": 60, "y": 270, "w": 840, "h": 70},
        {"x": 180, "y": 140, "w": 60, "h": 140},
        {"x": 450, "y": 140, "w": 60, "h": 140},
        {"x": 720, "y": 140, "w": 60, "h": 140},
    ]

    landmarks: list[LandmarkSpec] = []
    top_slots = [(120, 70), (390, 70), (660, 70)]
    bottom_slots = [(240, 390), (540, 390)]
    all_slots = top_slots + bottom_slots

    for idx, (lm_name, provenance) in enumerate(landmark_entries):
        pinned_pos = memory_input.pinned_landmarks.get(lm_name)
        is_locked = pinned_pos is not None
        bx, by = (
            (int(pinned_pos["x"]), int(pinned_pos["y"]))
            if pinned_pos is not None
            else all_slots[idx]
        )
        bw, bh = 180, 120
        is_top_row = by < 270
        door_side = "south" if is_top_row else "north"
        door_x = bx + bw // 2
        door_y = by + bh if is_top_row else by
        spawn_outside = {
            "x": door_x,
            "y": door_y + 28 if is_top_row else door_y - 28,
        }

        if not is_top_row and pinned_pos is None:
            normalized_paths.append(
                {"x": door_x - 30, "y": 330, "w": 60, "h": 70}
            )

        cue_note = (
            f" Sensory detail: {memory_input.sensory_cues[idx % len(memory_input.sensory_cues)]}."
            if memory_input.sensory_cues
            else ""
        )

        landmarks.append(
            LandmarkSpec(
                id=f"lm-{idx + 1}-{_slugify(lm_name)}",
                name=lm_name,
                kind=memory_input.kind.value,
                x=bx,
                y=by,
                w=bw,
                h=bh,
                door_side=door_side,
                door_x=door_x,
                door_y=door_y,
                spawn_outside=spawn_outside,
                wall_color=palette["wall_color"],
                roof_color=palette["roof_color"],
                accent_color=palette["accent_color"],
                interior_theme=InteriorTheme(
                    floor_primary=palette["floor_primary"],
                    floor_secondary=palette["floor_secondary"],
                    wall=palette["wall_color"],
                    trim=palette["roof_color"],
                    accent=palette["accent_color"],
                    layout="memory_room",
                ),
                memory=MemoryNode(
                    id=f"mem-{idx + 1}-{_slugify(lm_name)}",
                    title=lm_name,
                    category=memory_input.kind.value,
                    caption=f"{memory_input.story.strip()}{cue_note}",
                    greeting=(
                        f"Welcome to {lm_name} in {memory_input.place_name}. "
                        "Take a moment to explore this memory."
                    ),
                ),
                provenance=provenance,
                locked=is_locked,
            )
        )

    return WorldSpec(
        schema_version="0.2.0",
        title=memory_input.place_name.strip(),
        creator_name=memory_input.creator_name.strip() or "Workshop Creator",
        happy_place_kind=memory_input.kind.value,
        subtitle=memory_input.story.strip(),
        world_width=WORLD_WIDTH,
        world_height=WORLD_HEIGHT,
        interior_width=INTERIOR_WIDTH,
        interior_height=INTERIOR_HEIGHT,
        ground_tint=palette["ground_tint"],
        path_color=palette["path_color"],
        accent_color=palette["accent_color"],
        player_spawn={"x": 100, "y": 305},
        walkable_paths=normalized_paths,
        landmarks=landmarks,
        sensory_cues=list(memory_input.sensory_cues),
        artifacts=[
            {"kind": a.kind, "title": a.title, "caption": a.caption}
            for a in memory_input.artifacts
        ],
    )


def get_preset_input(preset_name: str) -> MemoryInput:
    """Return built-in workshop examples covering all three HappyPlaceKind modes."""
    presets: dict[str, MemoryInput] = {
        "village": MemoryInput(
            place_name="Grandparents' Village",
            kind=HappyPlaceKind.PERSONAL_UNMAPPED,
            story=(
                "Warm summer afternoons in my grandparents' quiet village, "
                "sharing sweet mangoes under the courtyard tree while evening "
                "lanterns glow along the dirt lane."
            ),
            sensory_cues=[
                "breeze through mango leaves",
                "cardamom tea from the kitchen",
                "distant temple bells at dusk",
            ],
            requested_landmarks=[
                "Courtyard Veranda",
                "Grandfather's Mango Tree",
                "Clay-Stove Kitchen",
            ],
            artifacts=[
                MemoryArtifact(
                    kind="sketch",
                    title="Courtyard Veranda",
                    caption="Pencil drawing of the tiled roof and wooden swing.",
                )
            ],
            creator_name="Workshop Participant",
        ),
        "mermaid": MemoryInput(
            place_name="Coral Tide Kingdom",
            kind=HappyPlaceKind.IMAGINARY,
            story=(
                "An underwater mermaid kingdom illuminated by bioluminescent "
                "pearls, where gentle sea turtles guide travelers between "
                "singing shell gardens."
            ),
            sensory_cues=[
                "shimmering turquoise currents",
                "chimes of glass shells",
                "warm sunlit ripples above",
            ],
            requested_landmarks=[
                "Pearl Gate Pavilion",
                "Singing Shell Garden",
                "Sea-Turtle Observatory",
            ],
            creator_name="Workshop Participant",
        ),
        "lisboa": MemoryInput(
            place_name="Chiado Morning Walk",
            kind=HappyPlaceKind.REAL_PLACE,
            story=(
                "Strolling past cobalt azulejo facades in Lisboa while Tram 28 "
                "rings its brass bell and fresh pastel de nata aroma drifts "
                "from the corner bakery."
            ),
            sensory_cues=[
                "warm pastel de nata",
                "soft fado guitar",
                "morning Tagus breeze",
            ],
            requested_landmarks=[
                "Corner Pastelaria",
                "Azulejo Bookshop",
                "Miradouro Bench",
            ],
            creator_name="Workshop Participant",
        ),
    }
    key = preset_name.lower().strip()
    if key not in presets:
        raise ValueError(f"Unknown preset '{preset_name}'. Choose from: {', '.join(presets)}")
    return presets[key]
