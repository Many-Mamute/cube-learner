"""
VERSION 10 - tables packed at 4 bits per entry.

WHAT CHANGED FROM VERSION 9 (search for "V10"):
  Every table entry is a number of moves from 0 to 14. A byte has 8 bits and can
  hold 0-255, so half of each byte was wasted. 4 bits hold 0-15, so V10 stores two
  entries per byte:

      byte k holds entry 2k in its low 4 bits and entry 2k+1 in its high 4 bits
      lookup(i):  b = table[i >> 1]            (i >> 1 is i // 2)
                  v = (b >> 4) if i is odd else (b & 15)

  Corner table 88 MB -> 44 MB, edge table 42.6 MB -> 21.3 MB. Same answers, same
  positions visited; each lookup costs a little more work. The memory saved is what
  makes V12's bigger table possible.
"""

import os, time
import numpy as np
from multiprocessing import Pool
from cube_solver_v4 import CubieModel, goal_for, TESTS
from cube_solver_v5 import DEEP_TESTS
from cube_solver_v6 import Tables
import cube_solver_v8 as v8
from cube_solver_v9 import build_machine, start_state, BIG_TEST

def pack4(table):
    """V10: squeeze a uint8 table (values 0-15) into half the bytes."""
    t = table.astype(np.uint8)
    if len(t) % 2:
        t = np.append(t, np.uint8(15))
    return (t[0::2] | (t[1::2] << 4)).astype(np.uint8).tobytes()

def load_packed(name):
    path = f"tables/{name}.p4"
    if not os.path.exists(path):
        with open(path, "wb") as f:
            f.write(pack4(np.load(f"tables/{name}.npy")))
    with open(path, "rb") as f:
        return f.read()

G = {}

def h(s):
    i = s[0] * 2187 + s[1]
    b = G["corners"][i >> 1]
    v = (b >> 4) if i & 1 else (b & 15)
    E = G["edges_a"]
    for e in s[2]:
        b = E[e >> 1]
        x = (b >> 4) if e & 1 else (b & 15)
        if x > v:
            v = x
    return v

def step(s, m):
    return v8.step(s, m)

def search(s, g, bound, ms, path, counter):
    counter[0] += 1
    hv = h(s)
    if g + hv > bound:
        return g + hv
    if hv == 0:
        return True
    smallest = 999
    nxt = G["machine"]
    for m in range(12):
        nm = nxt[ms * 12 + m]
        if nm < 0:
            continue
        path.append(m)
        r = search(step(s, m), g + 1, bound, nm, path, counter)
        if r is True:
            return True
        path.pop()
        smallest = min(smallest, r)
    return smallest

def job(args):
    s, prefix, ms, bound = args
    path, counter = list(prefix), [0]
    r = search(s, len(prefix), bound, ms, path, counter)
    return (path if r is True else None), (999 if r is True else r), counter[0]

def parallel_ida(model, start, machine, workers, search_fn, job_fn):
    """The V8/V9 driver: short budgets directly, then 2-move jobs on a pool of workers."""
    nodes = 0
    for bound in range(3):
        path, counter = [], [0]
        r = search_fn(start, 0, bound, 0, path, counter)
        nodes += counter[0]
        if r is True:
            return [model.MOVE_NAMES[m] for m in path], nodes
    starts = []
    for a in range(12):
        for b in range(12):
            if machine[a] >= 0 and machine[machine[a] * 12 + b] >= 0:
                starts.append((step(step(start, a), b), (a, b), machine[machine[a] * 12 + b]))
    bound = 3
    with Pool(workers) as pool:
        while True:
            found, nxt = None, 999
            for path, over, n in pool.imap_unordered(job_fn, [(s, p, ms, bound) for s, p, ms in starts]):
                nodes += n
                if path is not None:
                    found = path
                    break
                nxt = min(nxt, over)
            if found:
                pool.terminate()
                return [model.MOVE_NAMES[m] for m in found], nodes
            bound = nxt

def solve(model, tables, machine, scanned, workers):
    start = start_state(model, tables, scanned)       # also sets up V8's move tables
    G.update(corners=load_packed("pdb_corners_3x3"), edges_a=load_packed("pdb_edges_A"), machine=machine)
    return parallel_ida(model, start, machine, workers, search, job)

if __name__ == "__main__":
    m3 = CubieModel(3)
    t3 = Tables(m3)
    machine, _ = build_machine(m3)
    sizes = {n: os.path.getsize(f"tables/{n}.npy") for n in ("pdb_corners_3x3", "pdb_edges_A")}
    for n in sizes:
        load_packed(n)
        print(f"{n}: {sizes[n]/1e6:.1f} MB -> {os.path.getsize(f'tables/{n}.p4')/1e6:.1f} MB")
    for test in TESTS[2:] + DEEP_TESTS + [BIG_TEST]:
        scramble = test.split(": ")[1]
        scanned = m3.sc.apply_seq(m3.sc.solved(), scramble)
        t0 = time.time()
        sol, nodes = solve(m3, t3, machine, scanned, 2)
        secs = time.time() - t0
        assert m3.sc.apply_seq(scanned, " ".join(sol)) == goal_for(m3.sc, scanned)
        print(f"{test}\n  {len(sol)} quarter turns, {nodes:>11,} positions, {secs:6.2f}s   {' '.join(sol)}")
