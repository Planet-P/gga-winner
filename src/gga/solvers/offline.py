"""Off Line solver.

Used in the official local-play command. Placeholder center
click until the real mode-specific policy is wired.
"""
from src.gga.harness import clamp_click


def try_solve(brief, frame, window):
    if "off line" not in (brief or "").lower() and "offline" not in (brief or "").lower():
        return None
    return clamp_click({"tool": "click", "x": window[0] // 2,
                        "y": window[1] // 2}, window)
