import os

# Fastest maze shortest-path solver.
# Each maze is padded with a wall border in a bytearray, so neighbour
# steps need no bounds checks and never wrap.  A bidirectional BFS
# expands the smaller frontier one whole level at a time; visited
# cells are marked in the grid itself (1 = from S, 2 = from E), so
# there is no separate visited set or distance table.  The first
# meeting edge gives the shortest distance: a cell of the other side
# met from the current frontier is still in that side's frontier
# (had it been expanded earlier it would have met or claimed this
# cell), so df + db + 1 is exact.


def solve(chunk):
    rows = chunk.split(b"\n")
    if rows and not rows[-1]:
        rows.pop()
    cols = len(rows[0])
    width = cols + 2
    grid = bytearray(b"#" * ((len(rows) + 2) * width))
    start = width + 1
    for row in rows:
        grid[start:start + cols] = row
        start += width
    s = grid.index(83)  # 'S'
    e = grid.index(69)  # 'E'
    # No interior walls: the answer is the Manhattan distance.
    if grid.count(35) == len(grid) - len(rows) * cols:
        return abs(s // width - e // width) + abs(s % width - e % width)
    grid[s] = 1
    grid[e] = 2
    front_f = [s]
    front_b = [e]
    dist_f = 0
    dist_b = 0
    w = width
    while front_f and front_b:
        if len(front_f) <= len(front_b):
            frontier, own, other = front_f, 1, 2
        else:
            frontier, own, other = front_b, 2, 1
        # Meeting edge: frontier cell (dist_f or dist_b from its root)
        # to a cell of the other frontier, so the path is
        # dist_f + dist_b + 1 moves.
        meet = dist_f + dist_b + 1
        nxt = []
        append = nxt.append
        for idx in frontier:
            n = idx - 1
            v = grid[n]
            if v == other:
                return meet
            if v != 35 and v != own:
                grid[n] = own
                append(n)
            n = idx + 1
            v = grid[n]
            if v == other:
                return meet
            if v != 35 and v != own:
                grid[n] = own
                append(n)
            n = idx - w
            v = grid[n]
            if v == other:
                return meet
            if v != 35 and v != own:
                grid[n] = own
                append(n)
            n = idx + w
            v = grid[n]
            if v == other:
                return meet
            if v != 35 and v != own:
                grid[n] = own
                append(n)
        if own == 1:
            front_f = nxt
            dist_f += 1
        else:
            front_b = nxt
            dist_b += 1
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = next(f for f in os.listdir(in_dir) if f.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answers = [str(solve(chunk)) for chunk in data.split(b"\n\n") if chunk.strip(b"\n")]
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(answers) + "\n")


main()
