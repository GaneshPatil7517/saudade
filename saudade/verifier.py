"""Deterministic spatial/safety verifier and participant-respecting SI repair engine."""

from __future__ import annotations

from collections import deque
from dataclasses import replace

from saudade.elicitation import elicit_and_compile
from saudade.guardrails import evaluate_happy_place_safety, evaluate_world_spec_safety
from saudade.models import (
    LandmarkSpec,
    LoopIteration,
    LoopResult,
    MemoryInput,
    VerificationIssue,
    VerificationReport,
    WorldSpec,
)

GRID_STEP = 20
MIN_CLEARANCE = 16
WORLD_MARGIN = 16


def _point_in_rect(px: int, py: int, rx: int, ry: int, rw: int, rh: int, pad: int = 0) -> bool:
    return (rx - pad) <= px <= (rx + rw + pad) and (ry - pad) <= py <= (ry + rh + pad)


def _rects_overlap(a: LandmarkSpec, b: LandmarkSpec, clearance: int = MIN_CLEARANCE) -> bool:
    return not (
        a.x + a.w + clearance <= b.x
        or b.x + b.w + clearance <= a.x
        or a.y + a.h + clearance <= b.y
        or b.y + b.h + clearance <= a.y
    )


def _compute_door_and_spawn(
    x: int, y: int, w: int, h: int, door_side: str
) -> tuple[int, int, dict[str, int]]:
    if door_side == "north":
        return x + w // 2, y, {"x": x + w // 2, "y": y - 28}
    if door_side == "west":
        return x, y + h // 2, {"x": x - 28, "y": y + h // 2}
    if door_side == "east":
        return x + w, y + h // 2, {"x": x + w + 28, "y": y + h // 2}
    return x + w // 2, y + h, {"x": x + w // 2, "y": y + h + 28}


def _is_walkable_cell(gx: int, gy: int, spec: WorldSpec) -> bool:
    px = gx * GRID_STEP + GRID_STEP // 2
    py = gy * GRID_STEP + GRID_STEP // 2
    if px < 0 or py < 0 or px >= spec.world_width or py >= spec.world_height:
        return False
    return not any(_point_in_rect(px, py, lm.x, lm.y, lm.w, lm.h, pad=2) for lm in spec.landmarks)


def _bfs_reachable_cells(spec: WorldSpec) -> set[tuple[int, int]]:
    cols = spec.world_width // GRID_STEP
    rows = spec.world_height // GRID_STEP
    start = (
        max(0, min(cols - 1, spec.player_spawn["x"] // GRID_STEP)),
        max(0, min(rows - 1, spec.player_spawn["y"] // GRID_STEP)),
    )
    if not _is_walkable_cell(start[0], start[1], spec):
        return set()

    visited: set[tuple[int, int]] = {start}
    queue: deque[tuple[int, int]] = deque([start])

    while queue:
        cx, cy = queue.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < cols and 0 <= ny < rows and (nx, ny) not in visited:
                if _is_walkable_cell(nx, ny, spec):
                    visited.add((nx, ny))
                    queue.append((nx, ny))
    return visited


def verify_world_spec(
    spec: WorldSpec,
    *,
    admin_override: bool = False,
) -> VerificationReport:
    """Run deterministic safety, bounds, collision, doorway, and BFS reachability checks."""
    issues: list[VerificationIssue] = []

    safety = evaluate_world_spec_safety(spec, admin_override=admin_override)
    safety_ok = safety.safe
    if not safety_ok:
        issues.append(
            VerificationIssue(
                code="UNSAFE_CONTENT",
                severity="error",
                message=safety.reason,
            )
        )

    bounds_ok = True
    if not (
        WORLD_MARGIN <= spec.player_spawn["x"] <= spec.world_width - WORLD_MARGIN
        and WORLD_MARGIN <= spec.player_spawn["y"] <= spec.world_height - WORLD_MARGIN
    ):
        bounds_ok = False
        issues.append(
            VerificationIssue(
                code="SPAWN_OUT_OF_BOUNDS",
                severity="error",
                message="Player spawn is outside world bounds.",
            )
        )

    for lm in spec.landmarks:
        if (
            lm.x < WORLD_MARGIN
            or lm.y < WORLD_MARGIN
            or lm.x + lm.w > spec.world_width - WORLD_MARGIN
            or lm.y + lm.h > spec.world_height - WORLD_MARGIN
        ):
            bounds_ok = False
            issues.append(
                VerificationIssue(
                    code="LANDMARK_OUT_OF_BOUNDS",
                    severity="error",
                    message=f"Landmark '{lm.name}' exceeds world boundaries.",
                    target_id=lm.id,
                )
            )

    collisions_ok = True
    for i in range(len(spec.landmarks)):
        for j in range(i + 1, len(spec.landmarks)):
            a, b = spec.landmarks[i], spec.landmarks[j]
            if _rects_overlap(a, b):
                collisions_ok = False
                target = b if not b.locked else a
                issues.append(
                    VerificationIssue(
                        code="LANDMARK_OVERLAP",
                        severity="error",
                        message=f"Landmarks '{a.name}' and '{b.name}' overlap or lack clearance.",
                        target_id=target.id,
                    )
                )

    doorways_ok = True
    for lm in spec.landmarks:
        if _point_in_rect(
            spec.player_spawn["x"], spec.player_spawn["y"], lm.x, lm.y, lm.w, lm.h, pad=4
        ):
            doorways_ok = False
            issues.append(
                VerificationIssue(
                    code="PLAYER_SPAWN_BLOCKED",
                    severity="error",
                    message=f"Player spawn collides with landmark '{lm.name}'.",
                    target_id=lm.id,
                )
            )

        sx, sy = lm.spawn_outside["x"], lm.spawn_outside["y"]
        for other in spec.landmarks:
            if _point_in_rect(sx, sy, other.x, other.y, other.w, other.h, pad=4):
                doorways_ok = False
                issues.append(
                    VerificationIssue(
                        code="DOOR_SPAWN_BLOCKED",
                        severity="error",
                        message=(
                            f"Doorway spawn for '{lm.name}' is blocked by '{other.name}'."
                        ),
                        target_id=lm.id,
                    )
                )
                break

    reachable = _bfs_reachable_cells(spec)
    reachability_ok = True
    for lm in spec.landmarks:
        cell = (
            max(0, min(spec.world_width // GRID_STEP - 1, lm.spawn_outside["x"] // GRID_STEP)),
            max(0, min(spec.world_height // GRID_STEP - 1, lm.spawn_outside["y"] // GRID_STEP)),
        )
        if cell not in reachable:
            reachability_ok = False
            issues.append(
                VerificationIssue(
                    code="LANDMARK_UNREACHABLE",
                    severity="error",
                    message=f"Landmark '{lm.name}' doorway cannot be reached on foot.",
                    target_id=lm.id,
                )
            )

    checks = {
        "safety": safety_ok,
        "bounds": bounds_ok,
        "collisions": collisions_ok,
        "doorways": doorways_ok,
        "reachability": reachability_ok,
    }
    passed = all(checks.values())
    return VerificationReport(passed=passed, checks=checks, issues=issues)


def repair_world_spec(spec: WorldSpec, report: VerificationReport) -> WorldSpec:
    """Repair layout issues while NEVER silently moving participant-locked landmarks."""
    player_spawn = dict(spec.player_spawn)
    player_spawn["x"] = max(WORLD_MARGIN + 20, min(spec.world_width - WORLD_MARGIN - 20, player_spawn["x"]))
    player_spawn["y"] = max(WORLD_MARGIN + 20, min(spec.world_height - WORLD_MARGIN - 20, player_spawn["y"]))

    # Anchor locked participant landmarks first so movable ones route around them
    locked_landmarks = [lm for lm in spec.landmarks if lm.locked]
    placed_by_id: dict[str, LandmarkSpec] = {lm.id: lm for lm in locked_landmarks}
    obstacles: list[LandmarkSpec] = list(locked_landmarks)

    for lm in spec.landmarks:
        if lm.locked:
            continue

        nx = max(WORLD_MARGIN + 20, min(spec.world_width - lm.w - WORLD_MARGIN - 20, lm.x))
        ny = max(WORLD_MARGIN + 36, min(spec.world_height - lm.h - WORLD_MARGIN - 36, lm.y))
        candidate = replace(lm, x=nx, y=ny)

        attempts = 0
        while any(_rects_overlap(candidate, prev, clearance=MIN_CLEARANCE + 12) for prev in obstacles) and attempts < 24:
            attempts += 1
            next_x = candidate.x + candidate.w + MIN_CLEARANCE + 24
            next_y = candidate.y
            if next_x + candidate.w > spec.world_width - WORLD_MARGIN - 20:
                next_x = WORLD_MARGIN + 40
                next_y = candidate.y + candidate.h + MIN_CLEARANCE + 60
                if next_y + candidate.h > spec.world_height - WORLD_MARGIN - 36:
                    next_y = WORLD_MARGIN + 40
            candidate = replace(candidate, x=next_x, y=next_y)

        door_x, door_y, spawn_outside = _compute_door_and_spawn(
            candidate.x, candidate.y, candidate.w, candidate.h, candidate.door_side
        )
        candidate = replace(
            candidate,
            door_x=door_x,
            door_y=door_y,
            spawn_outside=spawn_outside,
        )
        placed_by_id[candidate.id] = candidate
        obstacles.append(candidate)

    ordered_landmarks = [placed_by_id[lm.id] for lm in spec.landmarks]

    # Ensure player_spawn is not inside any landmark
    for lm in ordered_landmarks:
        if _point_in_rect(player_spawn["x"], player_spawn["y"], lm.x, lm.y, lm.w, lm.h, pad=12):
            player_spawn = {"x": 80, "y": spec.world_height // 2}
            break

    return replace(spec, player_spawn=player_spawn, landmarks=ordered_landmarks)


def run_si_loop(
    memory_input: MemoryInput,
    max_iterations: int = 5,
    initial_spec: WorldSpec | None = None,
) -> LoopResult:
    """Execute the closed-loop SI workflow: safety -> compile -> verify -> repair."""
    safety = evaluate_happy_place_safety(memory_input)
    if not safety.safe:
        return LoopResult(
            accepted=False,
            safety=safety,
            world_spec=None,
            report=None,
            history=[
                LoopIteration(
                    iteration=0,
                    action="safety_guardrail",
                    passed=False,
                    issue_codes=["UNSAFE_CONTENT"],
                )
            ],
        )

    spec = initial_spec if initial_spec is not None else elicit_and_compile(memory_input)
    history: list[LoopIteration] = []

    for iteration in range(1, max_iterations + 1):
        report = verify_world_spec(spec, admin_override=memory_input.admin_override)
        history.append(
            LoopIteration(
                iteration=iteration,
                action="verify" if iteration == 1 else "repair_and_verify",
                passed=report.passed,
                issue_codes=[issue.code for issue in report.issues],
            )
        )
        if report.passed or not report.checks.get("safety", True):
            return LoopResult(
                accepted=report.passed,
                safety=safety,
                world_spec=spec,
                report=report,
                history=history,
            )

        repaired = repair_world_spec(spec, report)
        if repaired == spec:
            locked_names = [lm.name for lm in spec.landmarks if lm.locked]
            if locked_names:
                return LoopResult(
                    accepted=False,
                    safety=safety,
                    world_spec=spec,
                    report=report,
                    history=history,
                    needs_participant_input=True,
                    pending_question=(
                        "Spatial conflict involves participant-locked landmark(s): "
                        f"{', '.join(locked_names)}. Should we adjust their placement?"
                    ),
                )
        spec = repaired

    final_report = verify_world_spec(spec, admin_override=memory_input.admin_override)
    return LoopResult(
        accepted=final_report.passed,
        safety=safety,
        world_spec=spec,
        report=final_report,
        history=history,
    )
