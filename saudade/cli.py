"""CLI entry point for Saudade's guided 'Happy Place' workshop and SI Loop."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from saudade.elicitation import get_preset_input
from saudade.exporter import export_standalone_html
from saudade.models import HappyPlaceKind, MemoryInput
from saudade.verifier import run_si_loop


def _prompt_interactive() -> MemoryInput:
    print("\n=== Saudade: Happy Place Game Workshop ===")
    print("Describe a place that brings you calm, warmth, or joy.")
    print("1) Real place (e.g. a city or neighborhood)")
    print("2) Personal unmapped place (e.g. grandparents' village)")
    print("3) Imaginary or hybrid world (e.g. underwater mermaid kingdom)")

    choice = input("Choose setting type [1/2/3, default 2]: ").strip() or "2"
    kind_map = {
        "1": HappyPlaceKind.REAL_PLACE,
        "2": HappyPlaceKind.PERSONAL_UNMAPPED,
        "3": HappyPlaceKind.IMAGINARY,
    }
    kind = kind_map.get(choice, HappyPlaceKind.PERSONAL_UNMAPPED)

    place_name = input("Name of your happy place: ").strip() or "My Happy Place"
    story = input("Share a short uplifting memory or description: ").strip()
    raw_landmarks = input(
        "List 2-3 special spots/landmarks (comma-separated, optional): "
    ).strip()
    raw_cues = input(
        "List 1-3 sensory details (sounds/smells/colors, comma-separated, optional): "
    ).strip()

    landmarks = [s.strip() for s in raw_landmarks.split(",") if s.strip()]
    cues = [s.strip() for s in raw_cues.split(",") if s.strip()]

    return MemoryInput(
        place_name=place_name,
        kind=kind,
        story=story,
        sensory_cues=cues,
        requested_landmarks=landmarks,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="saudade",
        description="Saudade SI Loop prototype: elicit, verify, and export a Happy Place game.",
    )
    parser.add_argument(
        "--preset",
        choices=("village", "mermaid", "lisboa"),
        default="village",
        help="Built-in happy place preset to compile (default: village).",
    )
    parser.add_argument(
        "--interactive",
        action="store_true",
        help="Run the guided interactive workshop prompt.",
    )
    parser.add_argument(
        "--admin-override",
        action="store_true",
        help="Approve borderline/bittersweet prompts via workshop moderator override.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("web/world_spec.json"),
        help="Output path for the verified JSON world spec.",
    )
    parser.add_argument(
        "--export-html",
        type=Path,
        default=None,
        help="Optional path to export a standalone single-file HTML5 game (e.g. dist/index.html).",
    )
    args = parser.parse_args(argv)

    memory_input = _prompt_interactive() if args.interactive else get_preset_input(args.preset)
    if args.admin_override:
        from dataclasses import replace

        memory_input = replace(memory_input, admin_override=True)

    result = run_si_loop(memory_input)

    if not result.accepted or result.world_spec is None:
        if result.needs_participant_input:
            print(f"[PARTICIPANT CHECK] {result.pending_question}")
            return 2
        print(f"[GUARDRAIL] {result.safety.reason}")
        print(result.safety.gentle_redirect)
        return 1

    if result.safety.needs_moderator_review:
        print(f"[MODERATOR NOTE] {result.safety.reason}")

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(
        json.dumps(result.world_spec.to_dict(), indent=2), encoding="utf-8"
    )
    print(f"[OK] Verified '{result.world_spec.title}' in {len(result.history)} iteration(s).")
    print(f"[OK] Exported JSON world spec to {args.out}")

    if args.export_html is not None:
        export_standalone_html(result.world_spec, args.export_html)
        print(f"[OK] Exported standalone HTML5 game to {args.export_html}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
