"""Legality / fallback helpers shared by solvers and the core."""
from src.gga.memory import MemoryStore  # noqa: F401 (re-export for convenience)


def allowed_tools(tools):
    return {t.get("name") for t in (tools or [])
            if isinstance(t, dict) and t.get("name")}


def fallback_action(tools):
    allowed = allowed_tools(tools)
    if "skip" in allowed:
        return {"tool": "skip"}
    if "wait" in allowed:
        return {"tool": "wait"}
    return {"tool": "skip"}


def clamp_click(action, window):
    w, h = window
    x = max(0, min(int(action.get("x", 0)), w - 1))
    y = max(0, min(int(action.get("y", 0)), h - 1))
    return {"tool": "click", "x": x, "y": y}
