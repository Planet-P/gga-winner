"""Specialist solvers for the 4 public practice games.

Each solver: try_solve(brief, frame, window) -> action dict or None.
Return None whenever unsure so the generalist core can take over.
Never raise; the harness already guards exceptions, but be safe.
"""
