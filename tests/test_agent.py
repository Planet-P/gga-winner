"""No-dataset unit tests with mock observations/tools.

Run: python -m pytest -q   (or: python tests/test_agent.py)
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from agent import Agent  # noqa: E402
from src.gga.memory import MemoryStore  # noqa: E402


class FakeObs:
    def __init__(self, elapsed=1.0, brief="Asteroid shooter"):
        self.elapsed_s = elapsed
        self.window_size = (1280, 720)
        self.brief = brief
        self.frame = None


TOOLS = [{"name": "click"}, {"name": "skip"}, {"name": "wait"}]


def test_step_returns_legal_action():
    ag = Agent()
    out = ag.step(FakeObs(), TOOLS)
    assert isinstance(out, dict) and "tool" in out
    assert out["tool"] in {"click", "skip", "wait"}


def test_new_game_resets_stuck():
    ag = Agent()
    ag.step(FakeObs(elapsed=50.0), TOOLS)  # advance time first
    assert ag.last_elapsed == 50.0
    ag.stuck_count = 99
    ag.step(FakeObs(elapsed=0.1), TOOLS)  # time drops -> new game
    assert ag.last_elapsed == 0.1
    assert ag.stuck_count < 99


def test_memory_retrieval():
    m = MemoryStore()
    m.add("asteroid shooter", "abc", {"tool": "skip"}, 0.5)
    m.add("cavebots rts", "def", {"tool": "skip"}, 0.3)
    hits = m.retrieve_similar("asteroid shooter")
    assert hits and hits[0]["brief"] == "asteroid shooter"


def test_fallback_when_tools_empty():
    ag = Agent()
    out = ag.step(FakeObs(), [])
    assert out == {"tool": "skip"}


if __name__ == "__main__":
    test_step_returns_legal_action()
    test_new_game_resets_stuck()
    test_memory_retrieval()
    test_fallback_when_tools_empty()
    print("OK: all 4 tests passed")
