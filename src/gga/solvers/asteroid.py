"""Asteroid solver (shooter).

Heuristic: track bright motion toward center, fire when a blob
is near the crosshair. Placeholder until template/motion wiring.
"""
from src.gga.harness import clamp_click


def try_solve(brief, frame, window):
    if "asteroid" not in (brief or "").lower():
        return None
    return clamp_click({"tool": "click", "x": window[0] // 2,
                        "y": window[1] // 2}, window)
