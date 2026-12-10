# Saudade — Happy Place Game Factory Prototype

A self-contained, zero-dependency prototype demonstrating **Saudade's** **user = player = developer** factory workflow:
guiding non-programmers from fond memories (real cities, unmapped personal places like a grandparents' village, or imaginary worlds) through configurable emotional-safety guardrails, provenance-aware JSON world-spec compilation, closed-loop spatial verification & repair, and standalone HTML5 export.

## Structure
- `saudade/models.py`: Typed models (`MemoryInput`, `LandmarkSpec` with `provenance`/`locked`, `WorldSpec`, `SafetyResult`, `PeerFeedbackResult`, `LoopResult`).
- `saudade/guardrails_config.json`: Workshop-configurable rule file (`blocked_categories`, `soft_review_terms`, `bittersweet_context_hints`, `peer_feedback`).
- `saudade/guardrails.py`: Config-driven safety guardrails with background `"escalate_to_moderator"` / `"admin_override"` for bittersweet nostalgia, plus `evaluate_peer_feedback` for guarded peer evaluation.
- `saudade/elicitation.py`: Guided elicitation & compiler supporting `real_place`, `personal_unmapped`, and `imaginary` settings with participant-locked landmarks.
- `saudade/verifier.py`: Deterministic verifier (safety, bounds, AABB collisions, doorways, BFS reachability) and participant-respecting `verify -> repair` SI loop.
- `saudade/exporter.py`: Bundles a verified `WorldSpec` + Canvas runtime into a single standalone HTML file ready for GitHub Pages.
- `saudade/cli.py`: Workshop CLI (`python -m saudade`).
- `web/`: Zero-dependency HTML5 Canvas runner (`index.html`, `app.js`, `styles.css`).
- `tests/`: Unit tests using Python's built-in `unittest`.

## Quick Start

### 1. Run the Tests (Zero External Dependencies)
```bash
python -m unittest discover -s tests -v
```

### 2. Generate `world_spec.json` or Standalone GitHub-Pages HTML
```bash
# Built-in presets: village, mermaid, lisboa
python -m saudade --preset village --out web/world_spec.json --export-html dist/index.html

# Interactive workshop prompt (with optional --admin-override):
python -m saudade --interactive --out web/world_spec.json --export-html dist/index.html
```

### 3. Preview in the HTML5 Canvas Runner
Open `dist/index.html` directly, or serve `web/`:
```bash
python -m http.server 8000 --directory web
```
Walk with `WASD` / Arrow keys and press `E` near any doorway to enter its memory room.
