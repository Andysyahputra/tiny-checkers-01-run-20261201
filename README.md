# Tiny Checkers — the strongest checkers engine in 4 KB of Python

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Andysyahputra/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

Entry for the [make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201): a checkers engine (8x8 English draughts) in at most 4,096 bytes of Python.

`main.py` (4,050 bytes, Python 3.13 standard library only) is the whole engine: tuple-board negamax alpha-beta with iterative deepening, a 16,384-entry transposition table, compulsory-capture quiescence, killer + history move ordering, and a formula evaluation (man 100 / king 160, material-lead scaling, piece-square terms, back-rank guard, sparse-endgame pursuit, draw-pressure scaling).

Search runs on a frozen, deterministic node budget — never on a clock — so live trials and their replays play identical moves. Local practice trial (trial-0): Elo 1031, 5 wins / 12 draws / 7 losses, 122 s thinking of the 360 s clock, max move 0.5 s.
