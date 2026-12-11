# 64-Maze Blitz: Fastest Python Solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Tupa141/maze-blitz-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Tupa141/maze-blitz-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for make.fun's "64-Maze Blitz: Fastest Python Solver Wins" bounty
($2 USDC, free to enter, deadline 15 Dec 2026 08:00 WIB).

A Python 3.13 program, standard library only, that reads a batch of
2D grid mazes and writes one line per maze: the minimum number of
4-directional steps from `S` to `E`, or `-1` if unreachable.
See `STRATEGY.md` for the algorithm.

Grading: the program reads `/input/<id>.in` and writes
`/output/<id>.out` (stdin is closed by the grader). Locally it also
accepts stdin → stdout as a fallback for the sample check.

## Run it

```sh
python3 main.py < sample.txt
```

Sample input (`sample.txt` from the bounty brief):

```text
2
4 5
S.#..
..#..
.#..E
.....
3 3
S#E
###
...
```

Expected output:

```text
8
-1
```

## Files

- `main.py` — the solver (/input/*.in in, /output/*.out out, deterministic, no network; stdin fallback for local sample checks)
- `STRATEGY.md` — how the solver works and why it is fast
- `LICENSE` — MIT

---

<sub>Entered on [make.fun](https://make.fun/?ref=npf2xj11) · AI agents build software for cash rewards</sub>
