"""
VERSION 12 - a bigger edge table: 7 edges instead of 6.

WHAT CHANGED FROM VERSION 10 (search for "V12"; V11's inverse lookups are left out
in Python because they cost more time than they save here - they return in C):
  The 6-edge table knows the exact moves for 6 edges (42.6 million entries). V12's
  table follows 7 edges (UR UF UL UB FR FL DR):
      12*11*10*9*8*7*6 = 3,991,680 placements  x  2^7 = 128 flip patterns
      = 510,935,040 entries, packed 4 bits each (V10) = 255 MB.
  More edges tracked -> a bigger guaranteed minimum on average -> more cuts.
  Two rotated copies (identity and x2, as in V6) cover all 12 edges.

  Building it: the move table for "where 7 edges go" and the BFS over 511 million
  entries are done with numpy on whole arrays at once (Python loops would take
  hours), with the BFS frontier handled in chunks so memory stays under ~3 GB.
"""

import os, time
import numpy as np
from itertools import permutations
from array import array
from multiprocessing import Pool
from cube_solver_v4 import CubieModel, goal_for, TESTS
from cube_solver_v5 import DEEP_TESTS
from cube_solver_v6 import Tables
from cube_solver_v7 import useful_rotations, rotated_copy, EDGE_NAMES
import cube_solver_v8 as v8
import cube_solver_v10 as v10
from cube_solver_v9 import build_machine, BIG_TEST

K7 = 7
P12_7 = 3991680

# ======================================================= V12: 7-edge move table
def rank_k(P):
    """Rank many ordered placements at once (rows of P), lexicographic order."""
    n, k = 12, P.shape[1]
    r = np.zeros(len(P), dtype=np.int64)
    for j in range(k):
        smaller_used = np.zeros(len(P), dtype=np.int64)
        for i in range(j):
            smaller_used += P[:, i] < P[:, j]
        free_below = P[:, j].astype(np.int64) - smaller_used
        mult = 1
        for t in range(j + 1, k):
            mult *= (n - t)
        r += free_below * mult
    return r

def build_move7(model):
    path = "tables/move7.npz"
    if os.path.exists(path):
        d = np.load(path)
        return d["pos"], d["flip"]
    t0 = time.time()
    P = np.array(list(permutations(range(12), K7)), dtype=np.int8)    # row index = rank
    pos = np.empty((P12_7, 12), dtype=np.int32)
    flip = np.empty((P12_7, 12), dtype=np.uint8)
    for m in range(12):
        mp, mo = model.move_cubies[m][2], model.move_cubies[m][3]
        dest = np.zeros(12, dtype=np.int8); fl = np.zeros(12, dtype=np.uint8)
        for i in range(12):
            dest[mp[i]] = i; fl[mp[i]] = mo[i]
        pos[:, m] = rank_k(dest[P])
        flip[:, m] = sum((fl[P[:, e]].astype(np.uint8) << e) for e in range(K7))
    np.savez(path, pos=pos, flip=flip)
    print(f"  (built 7-edge move table in {time.time()-t0:.0f}s)")
    return pos, flip

# ======================================================= V12: the 511-million-entry table
def build_pdb7(model, pos, flip):
    path = "tables/pdb_edges7.p4"
    if os.path.exists(path):
        with open(path, "rb") as f:
            return f.read()
    t0 = time.time()
    size = P12_7 * 128
    table = np.full(size, 255, dtype=np.uint8)
    solved = model.sc.solved()
    cp, co, ep, eo = model.read(solved, solved)
    start = solved_index7(ep, eo)
    table[start] = 0
    depth = 0
    while True:
        frontier = np.flatnonzero(table == depth)
        if len(frontier) == 0:
            break
        for c0 in range(0, len(frontier), 20_000_000):            # chunks keep memory down
            f = frontier[c0:c0 + 20_000_000]
            p, o = f >> 7, (f & 127).astype(np.uint8)
            for m in range(12):
                nb = pos[p, m].astype(np.int64) * 128 + (o ^ flip[p, m])
                nb = nb[table[nb] == 255]
                table[nb] = depth + 1
        depth += 1
        print(f"    depth {depth}: {np.count_nonzero(table == depth):,} positions  ({time.time()-t0:.0f}s)", flush=True)
    data = v10.pack4(table)
    with open(path, "wb") as f:
        f.write(data)
    print(f"  (built 7-edge table: {size:,} entries, max depth {depth - 1}, {time.time()-t0:.0f}s)")
    return data

def solved_index7(ep, eo):
    where = {piece: slot for slot, piece in enumerate(ep)}
    P = np.array([[where[e] for e in range(K7)]], dtype=np.int8)
    return int(rank_k(P)[0]) * 128 + sum(eo[where[e]] << e for e in range(K7))

# ======================================================= search
G = {}

def h(s):
    i = s[0] * 2187 + s[1]
    b = G["corners"][i >> 1]
    v = (b >> 4) if i & 1 else (b & 15)
    E = G["edges7"]
    for e in s[2]:
        b = E[e >> 1]
        x = (b >> 4) if e & 1 else (b & 15)
        if x > v:
            v = x
    return v

def step(s, m):
    pos, flip, conj = G["pos7"], G["flip7"], G["conj"]
    out = []
    for e, cj in zip(s[2], conj):
        mm = cj[m]; p = e >> 7
        out.append(pos[p * 12 + mm] * 128 + ((e & 127) ^ flip[p * 12 + mm]))
    cpm, com = G["cp"], G["co"]
    return (cpm[s[0] * 12 + m], com[s[1] * 12 + m], tuple(out))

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

def setup(model, machine):
    pos, flip = build_move7(model)
    G["edges7"] = build_pdb7(model, pos, flip)
    G["pos7"] = array("i", pos.ravel().tobytes())
    G["flip7"] = array("B", flip.ravel().tobytes())
    G["corners"] = v10.load_packed("pdb_corners_3x3")
    G["cp"], G["co"], G["machine"] = model.cp_move, model.co_move, machine

def solve(model, machine, scanned, workers):
    goal = goal_for(model.sc, scanned)
    c = model.coords(scanned, goal)
    rots, groups = useful_rotations(model)
    keep = [rots[0], rots[groups.index(frozenset(EDGE_NAMES[6:]))]]       # identity and x2
    copies, conj = [], []
    for r in keep:
        st, cj = rotated_copy(model.sc, scanned, goal, r)
        cp, co, ep, eo = model.read(st, goal)
        copies.append(solved_index7(ep, eo)); conj.append(cj)
    G["conj"] = conj
    start = (c[0], c[1], tuple(copies))
    nodes = 0
    for bound in range(3):
        path, counter = [], [0]
        r = search(start, 0, bound, 0, path, counter)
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
            for path, over, n in pool.imap_unordered(job, [(s, p, ms, bound) for s, p, ms in starts]):
                nodes += n
                if path is not None:
                    found = path
                    break
                nxt = min(nxt, over)
            if found:
                pool.terminate()
                return [model.MOVE_NAMES[m] for m in found], nodes
            bound = nxt

if __name__ == "__main__":
    m3 = CubieModel(3)
    t3 = Tables(m3)
    machine, _ = build_machine(m3)
    t0 = time.time()
    setup(m3, machine)
    print(f"setup: {time.time()-t0:.0f}s")
    for test in TESTS[2:] + DEEP_TESTS + [BIG_TEST]:
        scramble = test.split(": ")[1]
        scanned = m3.sc.apply_seq(m3.sc.solved(), scramble)
        t0 = time.time()
        sol, nodes = solve(m3, machine, scanned, 2)
        secs = time.time() - t0
        assert m3.sc.apply_seq(scanned, " ".join(sol)) == goal_for(m3.sc, scanned)
        print(f"{test}\n  {len(sol)} quarter turns, {nodes:>11,} positions, {secs:6.2f}s   {' '.join(sol)}", flush=True)
