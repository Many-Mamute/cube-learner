"""
VERSION 5 - depth-first search with a "how far at least" table (IDA* + pattern databases).

WHAT CHANGED FROM VERSION 4 (search for "V5"):
  The bidirectional BFS has to STORE every position it reaches, so memory runs out
  long before a deep 3x3 is solved. V5 stores almost nothing while searching:

  1. Pattern databases (built once, saved in ./tables):
       corners table  - for every arrangement of the 8 corners (88 million), the
                        exact number of moves to solve just the corners.
       edges A table  - the same for the 6 edges UR UF UL UB FR FL (42.6 million).
       edges B table  - the same for the other 6 edges.
     Solving the whole cube takes at least as many moves as solving any part of it,
     so  h = max(corners, edges A, edges B)  never overestimates. On the 2x2 the
     corners table IS the whole puzzle, so h is the exact answer.

  2. IDA* ("iterative deepening A*"): a depth-first search with a move budget.
     Any branch where (moves made + h) is over the budget is cut immediately.
     If nothing is found, raise the budget by one and start again. The first
     solution found is optimal, and memory use is just the current path.

  The V3 pruning rules matter much more now: depth-first search has no `seen`
  dictionary to catch duplicates, so every redundant move sequence costs real time.

  Unchanged parts (stickers, pieces, move tables) are imported from V4.
"""

import os, time, sys
import numpy as np
from cube_solver_v4 import CubieModel, goal_for, allowed, P12_6, TESTS

sys.setrecursionlimit(10000)

# ======================================================= V5: building the tables
def bfs_table(size, start, neighbours, moves, name):
    """Breadth-first search over a whole (smaller) puzzle, done on numpy arrays.
    Result: table[i] = fewest moves from position i to solved (255 = unreachable)."""
    path = f"tables/{name}.npy"
    if os.path.exists(path):
        return np.load(path)
    t0 = time.time()
    table = np.full(size, 255, dtype=np.uint8)
    table[start] = 0
    frontier, depth = np.array([start], dtype=np.int64), 0
    while len(frontier):
        for m in moves:
            nb = neighbours(frontier, m)
            nb = nb[table[nb] == 255]                 # only positions not seen before
            table[nb] = depth + 1
        depth += 1
        frontier = np.flatnonzero(table == depth)
    np.save(path, table)
    print(f"  (built {name}: {size:,} entries, max depth {depth - 1}, {time.time()-t0:.0f}s)")
    return table

class Tables:
    def __init__(self, model):
        self.model = model
        cp_m = np.frombuffer(model.cp_move, dtype=np.int32).reshape(-1, 12)
        co_m = np.frombuffer(model.co_move, dtype=np.int32).reshape(-1, 12)
        pos_m = np.frombuffer(model.pos_move, dtype=np.int32).reshape(-1, 12)
        flip_m = np.frombuffer(model.flip_move, dtype=np.int32).reshape(-1, 12)
        faces = "UDFBRL" if model.n == 3 else "URF"
        moves = [m for m in range(12) if "UDFBRL"[m >> 1] in faces]
        solved = model.coords(model.sc.solved(), model.sc.solved())

        def corner_nb(idx, m):
            return cp_m[idx // 2187, m].astype(np.int64) * 2187 + co_m[idx % 2187, m]
        def edge_nb(idx, m):
            return pos_m[idx >> 6, m].astype(np.int64) * 64 + ((idx & 63) ^ flip_m[idx >> 6, m])

        # bytes objects: indexing one gives a plain Python int, the fastest lookup Python has
        self.corners = bfs_table(40320 * 2187, solved[0] * 2187 + solved[1], corner_nb, moves,
                                 f"pdb_corners_{model.n}x{model.n}").tobytes()
        if model.n == 3:
            self.edges_a = bfs_table(P12_6 * 64, solved[2], edge_nb, moves, "pdb_edges_A").tobytes()
            self.edges_b = bfs_table(P12_6 * 64, solved[3], edge_nb, moves, "pdb_edges_B").tobytes()

    def h(self, s):
        """Lower bound on moves left: the largest of the three tables."""
        c = self.corners[s[0] * 2187 + s[1]]
        if self.model.n == 2:
            return c
        return max(c, self.edges_a[s[2]], self.edges_b[s[3]])

# ======================================================= V5: IDA* search
def solve(model, tables, scanned):
    goal = goal_for(model.sc, scanned)
    start = model.coords(scanned, goal)
    faces = "UDFBRL" if model.n == 3 else "URF"
    moves = [m for m in range(12) if "UDFBRL"[m >> 1] in faces]
    path, nodes = [], 0

    def search(s, g, bound, last, before):
        """Depth-first: returns True when solved, else the smallest g+h that went over."""
        nonlocal nodes
        nodes += 1
        h = tables.h(s)
        if g + h > bound:
            return g + h                         # too far for this budget: cut the branch
        if h == 0:
            return True                          # every part solved = cube solved
        smallest = 999
        for m in moves:
            if not allowed(model, last, before, m):
                continue
            path.append(m)
            r = search(model.step(s, m), g + 1, bound, m, last)
            if r is True:
                return True
            path.pop()
            smallest = min(smallest, r)
        return smallest

    bound = tables.h(start)
    while True:
        r = search(start, 0, bound, None, None)
        if r is True:
            return [model.MOVE_NAMES[m] for m in path], nodes
        bound = r                                # next budget: the cheapest branch that was cut

# ======================================================= demo
DEEP_TESTS = ["3x3: R U F' L2 D B' R2 U' F D2 L'",
              "3x3: F2 R' U L D' B2 R F U2 L' B D"]

if __name__ == "__main__":
    t0 = time.time()
    models = {"2x2": CubieModel(2), "3x3": CubieModel(3)}
    tables = {k: Tables(m) for k, m in models.items()}
    print(f"setup (loading tables): {time.time()-t0:.1f}s")
    for test in TESTS + DEEP_TESTS:
        size, scramble = test.split(": ")
        model = models[size]
        scanned = model.sc.apply_seq(model.sc.solved(), scramble)
        t0 = time.time()
        sol, nodes = solve(model, tables[size], scanned)
        secs = time.time() - t0
        assert model.sc.apply_seq(scanned, " ".join(sol)) == goal_for(model.sc, scanned)
        print(f"{test}\n  {len(sol)} quarter turns, {nodes:>10,} positions visited, "
              f"{secs:.2f}s   {' '.join(sol)}")
