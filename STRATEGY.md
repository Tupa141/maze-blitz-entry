# Strategy: bit-parallel BFS, whole maze in one int

## The problem

Up to 64 mazes per batch, each up to 120x120 cells. For every maze,
find the shortest 4-directional path from `S` to `E`, or report `-1`.
Every hidden test must pass under a 0.75-second cap; among entries
that pass everything, the least total CPU time wins.

## The idea

Breadth-first search is unavoidable — the answer is a shortest path
in an unweighted grid — so the win is in making each BFS layer as
cheap as possible. Instead of visiting cells one by one in Python,
the whole maze is stored as a single Python int used as a bitset
(bit `r*C + c` = cell `(r, c)`). One BFS layer is then a handful of
big-int operations on the entire grid at once:

```
next = ((frontier << 1) & not_col0)        # neighbours to the right
     | ((frontier >> 1) & not_last_col)    # neighbours to the left
     | (frontier >> C)                     # neighbours above
     | (frontier << C)                     # neighbours below
next &= open_bits & ~visited
```

The two column masks stop a left/right shift spilling into the
neighbouring row. A 120x120 open maze needs about 238 layers, so
roughly 238 x ~6 big-int ops per maze — no per-cell and no per-row
Python loop at all. Parsing is a single `read().split()` over stdin,
and rows are scanned once while building the bitsets.

## Correctness notes

- `S` and `E` are walkable cells; walls (`#`) are never set in the
  open bitset, so the frontier can never cross a wall.
- Shifts are masked to the row width, so bits never spill into the
  next row.
- BFS expands layer by layer, so the first layer that contains `E`
  is the shortest distance; if a layer adds no new cell, `E` is
  unreachable and the answer is `-1`.
- The program is deterministic (no randomness, no dict/set ordering
  in the output path) and uses only the standard library.

## Measured locally (this VM, Python 3.12)

- Bounty sample: `8`, `-1` — correct.
- Extra checks: adjacent `S`/`E` (distance 1), fully walled maze
  (`-1`), a 2x2 diagonal maze (distance 2) — all correct.
- Worst case, 64 mazes of 120x120 fully open (distance 238 each):
  64 correct answers in ~0.13 s total.
- Random batch, 64 mazes of 120x120 with ~30% walls: ~0.10 s total.
- 300 random small mazes checked against a plain deque BFS:
  all answers match.
