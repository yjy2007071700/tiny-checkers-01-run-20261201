# tiny-checkers-01-run-20261201

![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/yjy2007071700/tiny-checkers-01-run-20261201/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/yjy2007071700/tiny-checkers-01-run-20261201/reward.svg)

A deterministic checkers engine in a single Python file under 4 KB, entered for [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201) on make.fun.

The engine uses bitboard negamax alpha-beta search with a transposition table, capture-only quiescence, and a fixed node budget. It reads the game from `MAKEFUN_ENV_URL`, chooses only from the env-provided legal moves, and uses no clock-based search, randomness, or model calls.

## Run it

```sh
MAKEFUN_ENV_URL=<env> python3 main.py
```
