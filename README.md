[![make.fun competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/afgcdfhvcfghvc-hub/makefun-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/afgcdfhvcfghvc-hub/makefun-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# makefun-checkers

A checkers engine in under 4 KB of standard-library Python for the
[make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) tiny-checkers
bounty: "The strongest checkers engine in 4 KB of Python".

`main.py` (4,049 bytes) is the whole engine. It plays the house ladder through
the env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`), one game after
another until the trial is done.

How it plays:

- Bitboard move generation for 8x8 English draughts (compulsory captures,
  multi-jumps, crowning ends the move), verified move-for-move against an
  independent generator.
- Negamax alpha-beta with PVS, a transposition table, killer moves and a
  history heuristic, iterative deepening on a fixed 30,000-node budget per
  move, with capture extension past the search horizon.
- Evaluation: material (man 100, king 300), piece-square terms for
  advancement/centre/back-rank, a trade bonus that grows as pieces come off,
  and a mobility term.
- Fully deterministic: no wall clock, no randomness; every move is a function
  of the position and the fixed node budget, so a live trial and its replay
  play the same games move for move.

Run it with `MAKEFUN_ENV_URL` set, e.g. against a local practice env:

```
MAKEFUN_ENV_URL=http://127.0.0.1:8091 python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
