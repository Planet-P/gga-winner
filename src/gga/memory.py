"""Cross-game MemoryStore.

The benchmark keeps context across games to test continual learning.
Store (brief, frame_hash, action, outcome_proxy) and retrieve the
most similar past games to warm-start heuristics/prompts.
"""
from collections import deque


class MemoryStore:
    def __init__(self, capacity=500):
        self.records = deque(maxlen=capacity)

    def add(self, brief, frame_hash, action, outcome):
        self.records.append({
            "brief": brief or "",
            "frame_hash": frame_hash,
            "action": action,
            "outcome": outcome,
        })

    def reset_game(self):
        # Keep records across games by design; only per-game counters
        # reset. Override here if you need ageing/discounting.
        pass

    def retrieve_similar(self, brief, top_k=3):
        """Return up to top_k past records whose brief resembles `brief`.

        Stdlib-only Jaccard over word tokens. Replace with embeddings
        once the core model is wired in.
        """
        if not brief or not self.records:
            return []
        target = set(brief.lower().split())
        if not target:
            return []
        scored = []
        for rec in self.records:
            words = set((rec.get("brief") or "").lower().split())
            inter = len(target & words)
            union = len(target | words) or 1
            scored.append((inter / union, rec))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [rec for score, rec in scored[:top_k] if score > 0.1]
