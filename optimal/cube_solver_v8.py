"""
VERSION 8 - search on several processor cores at once.

WHAT CHANGED FROM VERSION 7 (search for "V8"):
  IDA* explores one branch after another, so it only ever used one core. But the
  branches never need to talk to each other: the subtree under "R U" can be searched
  without knowing anything about the subtree under "F D'".

  So for each move budget, V8:
    1. lists every allowed 2-move start (about a hundred "jobs"),
    2. hands the jobs out to one worker process per core,
    3. stops all workers as soon as one finds a solution. Every job uses the same
       budget, so any solution found is the shortest one.

  Python can only run one line of Python at a time per process (the "GIL"), which
  is why this uses separate processes rather than threads. The tables are loaded
  once before the workers start, and the operating system shares that memory
  between them instead of copying it.

  The heuristic is V7's with 2 rotated copies (the fastest choice in Python).
"""

import time, os
from multiprocessing import Pool
from cube_solver_v4 import CubieModel, goal_for, allowed, TESTS
from cube_solver_v5 import DEEP_TESTS
from cube_solver_v6 import Tables
from cube_solver_v7 import useful_rotations, rotated_copy, EDGE_NAMES

# ======================================================= shared state (set before the workers start)
G = {}

def setup(model, tables, conj):
    G.update(model=model, corners=tables.corners, edges_a=tables.edges_a, conj=conj,
             cp=model.cp_move, co=model.co_move, pos=model.pos_move, flip=model.flip_move)

def h(s):
    v = G["corners"][s[0] * 2187 + s[1]]
    for e in s[2]:
        x = G["edges_a"][e]
        if x > v:
            v = x
    return v

def step(s, m):
    pos, flip = G["pos"], G["flip"]
    def es(e, mm):
        p = e >> 6
        return pos[p*12 + mm] * 64 + ((e & 63) ^ flip[p*12 + mm])
    return (G["cp"][s[0]*12 + m], G["co"][s[1]*12 + m],
            tuple(es(e, cj[m]) for e, cj in zip(s[2], G["conj"])))

def search(s, g, bound, last, before, path, counter):
    counter[0] += 1
    hv = h(s)
    if g + hv > bound:
        return g + hv
    if hv == 0:
        return True
    smallest = 999
    for m in range(12):
        if not allowed(G["model"], last, before, m):
            continue
        path.append(m)
        r = search(step(s, m), g + 1, bound, m, last, path, counter)
        if r is True:
            return True
        path.pop()
        smallest = min(smallest, r)
    return smallest

def job(args):
    """V8: one worker's job - search everything below one 2-move start."""
    s, prefix, bound = args
    path, counter = list(prefix), [0]
    r = search(s, len(prefix), bound, prefix[-1], prefix[0] if len(prefix) > 1 else None, path, counter)
    return (path if r is True else None), (999 if r is True else r), counter[0]

# ======================================================= V8: parallel IDA*
def solve(model, tables, scanned, workers):
    goal = goal_for(model.sc, scanned)
    c = model.coords(scanned, goal)
    rots, groups = useful_rotations(model)
    keep = [rots[0], rots[groups.index(frozenset(EDGE_NAMES[6:]))]]       # A and B, as in V6
    copies, conj = [], []
    for r in keep:
        st, cj = rotated_copy(model.sc, scanned, goal, r)
        copies.append(model.coords(st, goal)[2]); conj.append(cj)
    setup(model, tables, conj)
    start = (c[0], c[1], tuple(copies))

    # Short solutions (0-2 moves) are checked directly.
    nodes = 0
    for bound in range(3):
        path, counter = [], [0]
        r = search(start, 0, bound, None, None, path, counter)
        nodes += counter[0]
        if r is True:
            return [model.MOVE_NAMES[m] for m in path], nodes

    # The jobs: every allowed 2-move start.
    starts = []
    for a in range(12):
        for b in range(12):
            if allowed(model, a, None, b):
                starts.append((step(step(start, a), b), (a, b)))

    bound = 3
    with Pool(workers) as pool:                   # V8: the workers are created once (after setup)
        while True:
            found, nxt = None, 999
            for path, over, n in pool.imap_unordered(job, [(s, p, bound) for s, p in starts]):
                nodes += n
                if path is not None:
                    found = path
                    break                         # stop handing out jobs; others are dropped
                nxt = min(nxt, over)
            if found:
                pool.terminate()
                return [model.MOVE_NAMES[m] for m in found], nodes
            bound = nxt

# ======================================================= demo
if __name__ == "__main__":
    m3 = CubieModel(3)
    t3 = Tables(m3)
    cores = os.cpu_count()
    print(f"{cores} cores available")
    for test in TESTS[2:] + DEEP_TESTS:
        scramble = test.split(": ")[1]
        scanned = m3.sc.apply_seq(m3.sc.solved(), scramble)
        print(test)
        for w in (1, cores):
            t0 = time.time()
            sol, nodes = solve(m3, t3, scanned, w)
            secs = time.time() - t0
            assert m3.sc.apply_seq(scanned, " ".join(sol)) == goal_for(m3.sc, scanned)
            print(f"  {w} worker(s): {len(sol)} quarter turns, {nodes:>9,} positions visited, "
                  f"{secs:.2f}s   {' '.join(sol)}")
