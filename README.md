# Tiny Checkers Engine

A checkers engine in under 4 KB of Python for the make.fun bounty
"tiny-checkers-01-run-20261201".

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/notanzaalthofa-alt/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/notanzaalthofa-alt/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

## How it plays

`main.py` is the whole engine: pure Python standard library, no model
calls. It talks to the contest env at `MAKEFUN_ENV_URL` and plays
English draughts (forced captures, multi-jumps, kinging) with an
alpha-beta search under a fixed node budget, so every trial replays
move for move.

- Board: the 32 dark squares, men and kings
- Search: iterative-deepening alpha-beta, fixed 6,000 nodes a move,
  capture quiescence, material + advancement evaluation
- Deterministic: no clock, no unseeded randomness

## Run it

Set `MAKEFUN_ENV_URL` to the trial env and run `python3 main.py`.
