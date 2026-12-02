"""Core-model wrapper.

Plug the official starter here. Two options from the competition:
  - LLM agent: Gemma 4 31B on Transformers (official starter)
  - Decision model: Drex Max (official starter, outputs action probs)

Until wired in, Actor returns a safe skip so the harness stays legal.
"""


class Actor:
    def __init__(self, kind="gemma"):
        self.kind = kind
        self.model = None  # loaded lazily on the competition GPU

    def load(self):
        # TODO: load Gemma 4 31B / Drex Max checkpoint here.
        # Kaggle setup: RTX Pro 6000 (96GB), no internet at run time.
        self.model = None

    def propose(self, brief, frame_hash, genre):
        # TODO: return an action dict from the loaded model,
        # validated by Agent._legalize() against the live tools.
        return {"tool": "skip"}
