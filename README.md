# gga-winner

Hybrid generalist agent for Kaggle **Generalist Gaming Agents** ($50k, finals Mar 1, 2027).

> No win guarantee — the private 16 games decide. This repo aims to beat the
> Dec 1, 2026 public lead (0.588) and human baseline (0.701) by combining a
> robust harness, public-game solvers, and a generalist core with cross-game memory.

## Layout

```
gga-winner/
  agent.py                  # /kaggle/working/agent.py entry (defensive, schema-driven)
  src/gga/
    harness.py              # legality + fallback helpers
    memory.py               # cross-game MemoryStore + similarity retrieval
    router.py               # brief -> genre
    heuristics.py           # cheap genre defaults
    actor.py                # Gemma 4 31B / Drex Max wrapper (wire here)
    solvers/                # Cavebots / Asteroid / Blarglike / Off Line
  notebooks/gga-first-run.ipynb
  tests/test_agent.py       # no-dataset unit tests
```

## Run tests (no Kaggle data needed)

```bash
python -m pytest -q
# or
python tests/test_agent.py
```

## Kaggle notebook setup (summary)

1. Join the competition + start from an official starter (Gemma 4 31B or Drex Max).
2. Create a Kaggle Notebook: GPU **RTX Pro 6000**, internet **OFF**, 9h limit.
3. Emit `/kaggle/working/agent.py` (the `agent.py` in this repo), then `GGAInferenceServer().run()`.
4. Baseline order: pure generalist -> harness -> solvers -> router+memory.
5. Submit only after 4x10-min dry runs with zero crashes. Max 5 submits/day; pick up to 2 finals.

## Roadmap

- Weeks 1-2: reproduce starters, baselines, harness tests
- Weeks 3-4: public solvers to ~0.25 mean on the 4 practice games
- Weeks 5-7: generalist core (Gemma vs Drex vs Qwen by held-out test) + router
- Weeks 8-10: continual memory, stuck recovery, <200ms/step latency
- Weeks 11-12: team merge by Feb 22, finals by Mar 1, MIT release + writeup

## First experiment

Hybrid (harness + solvers + router) vs pure Gemma 4 31B on the 4 practice
games. Target: >= +0.08 mean lift. Kill rule: if the hybrid does not beat
the harness-only baseline on a held-out game, freeze solver expansion and
invest in memory/router instead.

## License

MIT (required by the competition for winning solutions).
