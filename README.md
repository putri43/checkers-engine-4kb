# checkers-engine-4kb

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/c/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/putri43/checkers-engine-4kb/rank.svg)](https://make.fun/c/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/putri43/checkers-engine-4kb/reward.svg)](https://make.fun/c/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,080 bytes of Python for [The strongest checkers engine in 4 KB of Python](https://make.fun/c/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201).

`main.py` is the whole engine: 64-bit bitboards, per-piece capture search, alpha-beta with a transposition table, iterative deepening to a fixed node budget (12,000 nodes/move), captures-only quiescence, and move ordering by transposition-table move, capture value, killers and history. Evaluation: man 100, king 300, piece-square terms and a progress term. Deterministic — no clock, no randomness.

Measured locally (kit practice trial): Elo 1096, 8 wins / 11 draws / 5 losses over 24 games against the house ladder.
