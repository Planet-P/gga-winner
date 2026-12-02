"""gga-winner agent entry.

Competition expects /kaggle/working/agent.py with:
    Agent.__init__() and Agent.step(obs, tools) -> Action dict
launched via GGAInferenceServer().run().

Design: defensive, schema-driven. Never crash the harness.
Layers: specialist solver -> stuck sweep -> generalist core -> legalize.
"""
import hashlib

from src.gga.memory import MemoryStore


class Agent:
    def __init__(self):
        self.memory = MemoryStore()
        self.last_elapsed = 0
        self.frames = []  # bounded ring of frame hashes
        self.stuck_count = 0

    def step(self, obs, tools):
        try:
            elapsed = float(getattr(obs, "elapsed_s", 0) or 0)
            window = getattr(obs, "window_size", (1280, 720)) or (1280, 720)
            brief = str(getattr(obs, "brief", "") or "")
            frame = getattr(obs, "frame", None)
            fhash = self._frame_hash(frame, brief)

            if elapsed < self.last_elapsed:  # new game -> reset per-game state
                self.memory.reset_game()
                self.stuck_count = 0
                self.frames.clear()
            self.last_elapsed = elapsed

            self.frames.append(fhash)
            if len(self.frames) > 30:
                self.frames.pop(0)
            recent = set(self.frames[-10:])
            self.stuck_count = self.stuck_count + 1 if len(recent) <= 2 else 0

            # 1) specialist solver for known practice games
            action = self._try_solver(brief, frame, fhash)
            if action is not None:
                return self._legalize(action, tools, window)

            # 2) stuck sweep: try to hit a Play/Start area and cycle
            if self.stuck_count > 8:
                action = {"tool": "click", "x": window[0] // 2,
                          "y": int(window[1] * 0.7)}
            # 3) generalist core
            else:
                action = self._generalist(brief, frame, fhash)

            self.memory.add(brief, fhash, action, None)
            return self._legalize(action, tools, window)
        except Exception:
            return self._fallback(tools)

    def _frame_hash(self, frame, brief):
        try:
            if frame is not None:
                tobytes = getattr(frame, "tobytes", None)
                if callable(tobytes):
                    return hashlib.md5(tobytes()).hexdigest()[:12]
        except Exception:
            pass
        return hashlib.md5(repr(brief).encode()).hexdigest()[:12]

    def _try_solver(self, brief, frame, fhash):
        # Per-game template/OCR solvers live in src/gga/solvers/.
        # Return None here until a solver is wired in.
        return None

    def _generalist(self, brief, frame, fhash):
        # TODO: wire the chosen core model (Gemma 4 31B / Drex Max / Qwen)
        # via src/gga/actor.py. Placeholder must stay legal.
        return {"tool": "skip"}

    def _legalize(self, action, tools, window):
        try:
            action = action or {}
            tool = action.get("tool", "skip")
            allowed = {t.get("name") for t in (tools or [])
                       if isinstance(t, dict) and t.get("name")}
            if allowed and tool not in allowed:
                return self._fallback(tools)
            if tool == "click":
                w, h = window
                x = max(0, min(int(action.get("x", 0)), w - 1))
                y = max(0, min(int(action.get("y", 0)), h - 1))
                return {"tool": "click", "x": x, "y": y}
            return action
        except Exception:
            return self._fallback(tools)

    def _fallback(self, tools):
        allowed = {t.get("name") for t in (tools or [])
                   if isinstance(t, dict) and t.get("name")}
        if "skip" in allowed:
            return {"tool": "skip"}
        if "wait" in allowed:
            return {"tool": "wait"}
        return {"tool": "skip"}
