"""
VERSION 11 - also look up the INVERSE position.

WHAT CHANGED FROM VERSION 10 (search for "V11"):
  If moves m1 m2 ... mk solve cube X, then the reverse sequence mk' ... m2' m1'
  turns a solved cube into X. Doing that to a solved cube gives X's "inverse", Y:
  Y needs exactly as many moves as X. But Y's pieces are arranged differently, so
  the tables can give Y a different (sometimes bigger) lower bound:

      h = max( tables looked up on X,  tables looked up on Y )

  How Y is found without searching for it:
    - "piece p is in slot s" in X  <=>  "piece s is in slot p" in Y
      (the inverse just swaps the roles of pieces and slots), and twists are negated.
    - So V11 carries X's full piece lists (which piece is in each slot, and how it
      is turned), updated with every move, and reads Y's table numbers from them.

  Correctness check in the demo: Y read this way matches Y built from stickers.
"""

import time
from multiprocessing import Pool
from itertools import permutations
from cube_solver_v4 import CubieModel, goal_for, perm_rank, pos6_rank, EDGE_NAMES, FACES, TESTS
from cube_solver_v5 import DEEP_TESTS
from cube_solver_v6 import Tables, rotate_whole_cube
import cube_solver_v8 as v8
import cube_solver_v10 as v10
from cube_solver_v9 import build_machine, start_state, BIG_TEST

G = {}

def setup_inverse(model):
    """V11: the move as piece lists, a fast rank lookup, and the x2 slot map."""
    G["mc"] = model.move_cubies
    G["rank8"] = {p: perm_rank(list(p)) for p in permutations(range(8))}
    k = model.n - 1
    pos = {}
    for i, name in enumerate(EDGE_NAMES):
        nv = [FACES[[f[0] for f in FACES].index(c)][1] for c in name]
        pos[i] = tuple(k * (nv[0][j] + nv[1][j]) for j in range(3))
    back = {v: i for i, v in pos.items()}
    G["S"] = [back[(p[0], -p[1], -p[2])] for p in (pos[i] for i in range(12))]   # x2 rotation

def inverse_h(xcp, xco, xep, xeo):
    """V11: table lookups on the inverse of X, read straight from X's piece lists."""
    inv = [0] * 8
    for slot, piece in enumerate(xcp):
        inv[piece] = slot
    co = 0
    for i in range(6, -1, -1):
        co = co * 3 + (-xco[inv[i]]) % 3
    c = G["rank8"][tuple(inv)] * 2187 + co
    a = pos6_rank(xep[:6]) * 64 + (xeo[0] | xeo[1] << 1 | xeo[2] << 2 | xeo[3] << 3 | xeo[4] << 4 | xeo[5] << 5)
    S = G["S"]
    b = pos6_rank([S[xep[S[j]]] for j in range(6)]) * 64 + sum(xeo[S[j]] << j for j in range(6))
    return c, a, b

def lookup(table, i):
    x = table[i >> 1]
    return (x >> 4) if i & 1 else (x & 15)

def h(s):
    v = v10.h(s[0])
    if v > G["bound_left"]:                    # already cut by X's tables: skip the extra work
        return v
    c, a, b = inverse_h(*s[1])
    C, E = v10.G["corners"], v10.G["edges_a"]
    return max(v, lookup(C, c), lookup(E, a), lookup(E, b))

def step(s, m):
    mpc, moc, mpe, moe = G["mc"][m]
    xcp, xco, xep, xeo = s[1]
    return (v8.step(s[0], m),
            (tuple(xcp[mpc[i]] for i in range(8)), tuple((xco[mpc[i]] + moc[i]) % 3 for i in range(8)),
             tuple(xep[mpe[i]] for i in range(12)), tuple(xeo[mpe[i]] ^ moe[i] for i in range(12))))

def search(s, g, bound, ms, path, counter):
    counter[0] += 1
    G["bound_left"] = bound - g
    hv = h(s)
    if g + hv > bound:
        return g + hv
    if hv == 0:
        return True
    smallest = 999
    nxt = v10.G["machine"]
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

def solve(model, tables, machine, scanned, workers):
    goal = goal_for(model.sc, scanned)
    base = start_state(model, tables, scanned)
    v10.G.update(corners=v10.load_packed("pdb_corners_3x3"), edges_a=v10.load_packed("pdb_edges_A"),
                 machine=machine)
    setup_inverse(model)
    cp, co, ep, eo = model.read(scanned, goal)
    start = (base, (tuple(cp), tuple(co), tuple(ep), tuple(eo)))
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

def check(model):
    """Y read from X's pieces must equal Y built from stickers."""
    import random
    setup_inverse(model)
    sc, solved = model.sc, model.sc.solved()
    for _ in range(200):
        seq = [random.choice(model.MOVE_NAMES) for _ in range(20)]
        x = sc.apply_seq(solved, " ".join(seq))
        inv_seq = " ".join((m[0] if m.endswith("'") else m + "'") for m in reversed(seq))
        y = sc.apply_seq(solved, inv_seq)
        cp, co, ep, eo = model.read(x, solved)
        c, a, b = inverse_h(cp, co, ep, eo)
        yc = model.coords(y, solved)
        yb = model.coords(rotate_whole_cube(sc, y, solved, (1, 0, 0), 2)[0], solved)[2]
        assert (c, a, b) == (yc[0] * 2187 + yc[1], yc[2], yb)
    print("inverse numbers match the sticker-built inverse on 200 random cubes")

if __name__ == "__main__":
    m3 = CubieModel(3)
    t3 = Tables(m3)
    machine, _ = build_machine(m3)
    check(m3)
    for test in TESTS[2:] + DEEP_TESTS:
        scramble = test.split(": ")[1]
        scanned = m3.sc.apply_seq(m3.sc.solved(), scramble)
        print(test)
        for label, fn in (("V10 (no inverse)", lambda: v10.solve(m3, t3, machine, scanned, 2)),
                          ("V11 (+ inverse) ", lambda: solve(m3, t3, machine, scanned, 2))):
            t0 = time.time()
            sol, nodes = fn()
            secs = time.time() - t0
            assert m3.sc.apply_seq(scanned, " ".join(sol)) == goal_for(m3.sc, scanned)
            print(f"  {label}: {len(sol)} quarter turns, {nodes:>11,} positions, {secs:6.2f}s   {' '.join(sol)}")
