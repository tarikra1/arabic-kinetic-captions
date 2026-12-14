"""v0.2.0 Extensions: Declarative Arabic kinetic scene timeline schema validator."""

from __future__ import annotations

SUPPORTED_STYLES = {"line", "hero", "arc", "behind", "neon", "glass", "wall", "box", "chips", "counter"}


def validate_kinetic_plan(plan: dict) -> list[str]:
    errors: list[str] = []
    scenes = plan.get("scenes")
    if not isinstance(scenes, list) or not scenes:
        return ["`scenes` must be a non-empty list of kinetic caption cues."]
    prev_end = 0.0
    for idx, cue in enumerate(scenes):
        style = cue.get("style")
        if style not in SUPPORTED_STYLES:
            errors.append(f"Scene {idx}: unsupported style {style!r}.")
        start = float(cue.get("start", -1))
        end = float(cue.get("end", -1))
        if start < 0 or end <= start:
            errors.append(f"Scene {idx}: invalid timing range ({start} -> {end}).")
        if start < prev_end - 1e-3:
            errors.append(f"Scene {idx}: overlaps previous scene end ({start} < {prev_end}).")
        prev_end = max(prev_end, end)
    return errors
