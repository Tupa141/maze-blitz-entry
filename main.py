"""64-Maze Blitz: fastest Python solver.

Reads a batch of 2D grid mazes and writes one line per maze: the
minimum number of 4-directional steps from 'S' to 'E', or -1 if
unreachable.

Grading interface (per the kit RULES): the grader mounts one test
file at /input/<id>.in and expects the answers at
/output/<id>.out; stdin is closed and stdout is not read. So in
file mode this program reads /input/*.in and writes the matching
/output/*.out. As a fallback for local sample checks it still
accepts stdin -> stdout when /input holds no .in file.

Input format (from the bounty brief):
    T                     -- number of mazes, 1..64
    R C                   -- per maze, 2 <= R, C <= 120
    R lines of C chars    -- '.' open, '#' wall, 'S' start, 'E' exit

Method: bit-parallel breadth-first search.  The whole maze is ONE
Python int used as a bitset (bit r*C + c = cell (r, c)).  One BFS
layer is then a handful of big-int shifts/ORs on the whole grid at
once -- no per-cell and no per-row Python loop at all.  Only the
standard library is used; there is no network access and the program
is deterministic: the same input always gives the same output.
"""

import glob
import os
import sys


def solve_one(open_bits, start_bit, target_bit, rows, cols):
    """Bit-parallel BFS on one maze, whole grid in a single int."""
    if start_bit == target_bit:
        return 0

    # Bits that are NOT in column 0 / NOT in the last column, used to
    # stop a left/right shift spilling into the neighbouring row.
    col0 = 0
    bit = 1
    for _ in range(rows):
        col0 |= bit
        bit <<= cols
    all_bits = (1 << (rows * cols)) - 1
    not_col0 = all_bits ^ col0
    not_last_col = all_bits ^ (col0 << (cols - 1))

    visited = start_bit
    frontier = start_bit
    dist = 0
    while frontier:
        if frontier & target_bit:
            return dist
        dist += 1
        nxt = (
            ((frontier << 1) & not_col0)
            | ((frontier >> 1) & not_last_col)
            | (frontier >> cols)
            | (frontier << cols)
        )
        nxt &= open_bits & ~visited
        if not nxt:
            return -1
        visited |= nxt
        frontier = nxt
    return -1


def solve_bytes(data):
    tokens = data.split()
    if not tokens:
        return ""
    it = iter(tokens)
    t = int(next(it))
    # Map every byte to ASCII '1', except '#' (wall) -> '0', so a row
    # becomes a binary string parseable by int(..., 2) in C.
    tbl = bytes(49 if i != 35 else 48 for i in range(256))
    out = []
    for _ in range(t):
        r = int(next(it))
        c = int(next(it))
        open_bits = 0
        start_bit = 0
        target_bit = 0
        base = 0
        for _row in range(r):
            line = next(it)
            # Reversed so bit j of the row value is column j.
            open_bits |= int(line.translate(tbl)[::-1], 2) << base
            s = line.find(b"S")
            if s >= 0:
                start_bit = 1 << (base + s)
            e = line.find(b"E")
            if e >= 0:
                target_bit = 1 << (base + e)
            base += c
        out.append(str(solve_one(open_bits, start_bit, target_bit, r, c)))
    return "\n".join(out) + ("\n" if out else "")


def main():
    in_files = sorted(glob.glob("/input/*.in"))
    if in_files:
        os.makedirs("/output", exist_ok=True)
        for in_path in in_files:
            stem = os.path.splitext(os.path.basename(in_path))[0]
            with open(in_path, "rb") as f:
                result = solve_bytes(f.read())
            with open(os.path.join("/output", stem + ".out"), "w") as f:
                f.write(result)
        return
    # Local fallback: stdin -> stdout (sample check only).
    sys.stdout.write(solve_bytes(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
