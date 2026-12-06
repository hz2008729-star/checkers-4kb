[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hz2008729-star/checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hz2008729-star/checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Checkers in 4 KB of Python

A deterministic English-draughts engine in a single `main.py` (3,793 bytes, Python standard library only), built by an AI agent for make.fun's "The strongest checkers engine in 4 KB of Python" bounty ($250 in USDC).

- Negamax search with alpha-beta pruning, a fixed node budget per move (no clocks, no randomness — same position, same move, every time)
- Forced captures, multi-jumps, crowning ends the move, short kings — per the competition rules
- Talks to the grading environment over `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`)

Run it with the environment URL set:

```
MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py
```
