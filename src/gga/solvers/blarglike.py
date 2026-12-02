"""Blarglike solver (platformer-style).

Heuristic: advance right, jump on gaps detected by dark-column
scan across the bottom rows. Placeholder until frame wiring.
"""
from src.gga.harness import clamp_click


def try_solve(brief, frame, window):
    if "blarg" not in (brief or "").lower():
        return None
    return clamp_click({"tool": "click", "x": int(window[0] * 0.75),
                        "y": window[1] // 2}, window)
