"""Cavebots solver (RTS).

Known scoring quirk: score = survival time, so pressing Play
instantly saves seconds. Priorities after Play: Generator on hard
terrain -> Patrol/Turret -> defend -> destroy enemy base.

Public-solver baseline caps near 0.248/0.250 on this game.
"""
from src.gga.harness import clamp_click


def try_solve(brief, frame, window):
    if "cave" not in (brief or "").lower():
        return None
    # TODO: template-match the Play button first frame, then
    # place Generator. Placeholder center-click keeps harness legal.
    return clamp_click({"tool": "click", "x": window[0] // 2,
                        "y": int(window[1] * 0.7)}, window)
