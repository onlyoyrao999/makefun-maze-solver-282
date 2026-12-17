"""Fastest Python maze shortest-path solver.

Input: the single <id>.in file in MAKEFUN_INPUT_DIR (fallback /input).
It holds one or more mazes separated by exactly one empty line; each maze
is R lines of C chars from '#', '.', 'S', 'E' with exactly one S and one E.
Output: /output/<id>.out (MAKEFUN_OUTPUT_DIR overrides), one integer per
maze: the shortest 4-directional S->E path length in moves, or -1.

Algorithm: bidirectional BFS over a wall-padded byte grid (border cells
are walls, so neighbor checks need no bounds tests), always expanding the
smaller frontier one whole level at a time. When an expansion level first
touches cells visited by the other side, the best candidate over that
whole level is the optimum: any shorter path would already have produced
a contact at or before this level. Distances live in two int lists
indexed by flat cell id; -1 means unvisited.
"""

import os

WALL = 35  # ord('#')


def solve_maze(rows):
    """rows: list of bytes, each the same length. Return distance or -1."""
    R = len(rows)
    C = len(rows[0])
    W = C + 2  # padded stride; border cells are walls
    grid = bytearray(b"#" * (W * (R + 2)))
    start = goal = -1
    for r, row in enumerate(rows):
        base = (r + 1) * W + 1
        grid[base:base + C] = row
        s = row.find(b"S")
        if s >= 0:
            start = base + s
        e = row.find(b"E")
        if e >= 0:
            goal = base + e
    if start < 0 or goal < 0:
        return -1

    n = len(grid)
    dist_a = [-1] * n
    dist_b = [-1] * n
    dist_a[start] = 0
    dist_b[goal] = 0
    front_a = [start]
    front_b = [goal]
    depth_a = 0
    depth_b = 0
    g = grid

    while front_a and front_b:
        # Expand the smaller frontier by one level. The two branches are
        # mirror images; they are written out separately to keep the hot
        # loop free of indirection.
        if len(front_a) <= len(front_b):
            depth_a += 1
            d = depth_a
            da, db = dist_a, dist_b
            nxt = []
            append = nxt.append
            best = -1
            for cell in front_a:
                nb = cell - 1
                if g[nb] != WALL and da[nb] < 0:
                    other = db[nb]
                    if other >= 0:
                        cand = d + other
                        if best < 0 or cand < best:
                            best = cand
                    else:
                        da[nb] = d
                        append(nb)
                nb = cell + 1
                if g[nb] != WALL and da[nb] < 0:
                    other = db[nb]
                    if other >= 0:
                        cand = d + other
                        if best < 0 or cand < best:
                            best = cand
                    else:
                        da[nb] = d
                        append(nb)
                nb = cell - W
                if g[nb] != WALL and da[nb] < 0:
                    other = db[nb]
                    if other >= 0:
                        cand = d + other
                        if best < 0 or cand < best:
                            best = cand
                    else:
                        da[nb] = d
                        append(nb)
                nb = cell + W
                if g[nb] != WALL and da[nb] < 0:
                    other = db[nb]
                    if other >= 0:
                        cand = d + other
                        if best < 0 or cand < best:
                            best = cand
                    else:
                        da[nb] = d
                        append(nb)
            if best >= 0:
                return best
            front_a = nxt
        else:
            depth_b += 1
            d = depth_b
            da, db = dist_b, dist_a
            nxt = []
            append = nxt.append
            best = -1
            for cell in front_b:
                nb = cell - 1
                if g[nb] != WALL and da[nb] < 0:
                    other = db[nb]
                    if other >= 0:
                        cand = d + other
                        if best < 0 or cand < best:
                            best = cand
                    else:
                        da[nb] = d
                        append(nb)
                nb = cell + 1
                if g[nb] != WALL and da[nb] < 0:
                    other = db[nb]
                    if other >= 0:
                        cand = d + other
                        if best < 0 or cand < best:
                            best = cand
                    else:
                        da[nb] = d
                        append(nb)
                nb = cell - W
                if g[nb] != WALL and da[nb] < 0:
                    other = db[nb]
                    if other >= 0:
                        cand = d + other
                        if best < 0 or cand < best:
                            best = cand
                    else:
                        da[nb] = d
                        append(nb)
                nb = cell + W
                if g[nb] != WALL and da[nb] < 0:
                    other = db[nb]
                    if other >= 0:
                        cand = d + other
                        if best < 0 or cand < best:
                            best = cand
                    else:
                        da[nb] = d
                        append(nb)
            if best >= 0:
                return best
            front_b = nxt
    return -1


def solve(data):
    """data: raw input bytes. Return list of answers, one per maze."""
    answers = []
    rows = []
    for line in data.split(b"\n"):
        line = line.rstrip(b"\r")
        if line:
            rows.append(line)
        elif rows:
            answers.append(solve_maze(rows))
            rows = []
    if rows:
        answers.append(solve_maze(rows))
    return answers


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        return
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("".join("%d\n" % a for a in answers))


if __name__ == "__main__":
    main()
