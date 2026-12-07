# Saudade — Happy Place SI Loop Prototype

A self-contained prototype demonstrating **Saudade's** core player-as-developer workflow:
guiding non-programmers from fond memories (real cities, unmapped personal places like a grandparents' village, or imaginary worlds) through emotional-safety guardrails, JSON world-spec compilation, closed-loop spatial verification & repair, and an HTML5 Canvas preview.

## Structure
- `saudade/models.py`: Typed data models for `MemoryInput`, `WorldSpec`, `VerificationReport`, and `LoopResult`.
- `saudade/guardrails.py`: Emotional-safety and non-violence guardrails with gentle "happy place" redirection.
- `saudade/elicitation.py`: Guided elicitation & compiler supporting `real_place`, `personal_unmapped`, and `imaginary` settings.
- `saudade/verifier.py`: Deterministic verifier (safety, bounds, AABB collisions, doorways, BFS reachability) and `verify -> repair` SI loop.
- `saudade/cli.py`: Workshop CLI (`python -m saudade`).
- `web/`: Zero-dependency HTML5 Canvas runner (`index.html`, `app.js`, `styles.css`).
- `tests/`: Unit tests using Python's built-in `unittest`.

## Quick Start

### 1. Run the Tests (Zero External Dependencies)
```bash
python -m unittest discover -s tests -v
```

### 2. Generate a Verified `world_spec.json`
```bash
# Built-in presets: village, mermaid, lisboa
python -m saudade --preset village --out web/world_spec.json

# Or run the interactive workshop prompt:
python -m saudade --interactive --out web/world_spec.json
```

### 3. Preview in the HTML5 Canvas Runner
Serve the `web/` directory locally:
```bash
python -m http.server 8000 --directory web
```
Then open `http://localhost:8000` in your browser. Walk with `WASD` / Arrow keys and press `E` near any doorway to enter its memory room.
