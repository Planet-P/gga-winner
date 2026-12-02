"""Genre router: brief + first frames -> genre-specific heuristics."""

GENRES = ("rts", "platformer", "shooter", "puzzle", "racing", "general")


def classify(brief, frame_hashes=None):
    """Stdlib-only keyword classifier. Improve with embeddings later."""
    text = (brief or "").lower()
    if any(k in text for k in ("dig", "robot", "build", "base", "survive")):
        return "rts"
    if any(k in text for k in ("jump", "platform", "climb", "run")):
        return "platformer"
    if any(k in text for k in ("shoot", "asteroid", "enemy", "fire")):
        return "shooter"
    if any(k in text for k in ("puzzle", "solve", "match", "grid")):
        return "puzzle"
    if any(k in text for k in ("race", "drive", "lap", "car")):
        return "racing"
    return "general"
