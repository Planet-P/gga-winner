"""Genre heuristics: cheap, schema-safe default actions.

Kept deliberately small and legal: each helper returns an action
dict that Agent._legalize() will validate against the live tools.
"""


def shooter(window):
    # Aim center, fire on motion. Placeholder coords; tune per game.
    w, h = window
    return {"tool": "click", "x": w // 2, "y": h // 2}


def platformer(window):
    w, h = window
    return {"tool": "click", "x": int(w * 0.75), "y": int(h * 0.5)}


def puzzle(window):
    # Slow systematic sweep: walk a small grid over time.
    w, h = window
    return {"tool": "click", "x": w // 3, "y": h // 3}


def rts(window):
    w, h = window
    return {"tool": "click", "x": w // 2, "y": int(h * 0.8)}


def racing(window):
    w, h = window
    return {"tool": "click", "x": int(w * 0.6), "y": h // 2}


GENRE_HEURISTICS = {
    "shooter": shooter,
    "platformer": platformer,
    "puzzle": puzzle,
    "rts": rts,
    "racing": racing,
}


def heuristic_for(genre, window):
    return GENRE_HEURISTICS.get(genre, lambda w: {"tool": "skip"})(window)
