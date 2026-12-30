"""
VERSION 7 - more lower bounds from the same table (extra symmetric lookups).

WHAT CHANGED FROM VERSION 6 (search for "V7"):
  V6 used the x2 rotation so the A table could also measure the B edges. But the
  cube can be rotated 24 ways, and each rotation brings a DIFFERENT group of 6 real
  edges into the A slots. Every one of those groups needs at least as many moves
  as its table entry, so each extra rotated copy gives another lower bound for free
  (no new table). h = the largest of them, so more branches get cut.

  The trade-off: each extra copy costs one more table step and lookup per position.
  The demo measures a few choices of how many copies to keep and uses the best.
"""

import time
from cube_solver_v4 import CubieModel, goal_for, allowed, FACES, EDGE_NAMES, TESTS
from cube_solver_v5 import DEEP_TESTS
from cube_solver_v6 import Tables, edge_step

# ======================================================= V7: all 24 rotations
def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))

def apply(r, v):
    return tuple(sum(r[i][k] * v[k] for k in range(3)) for i in range(3))

X = ((1, 0, 0), (0, 0, 1), (0, -1, 0))        # quarter turn of the whole cube about the R-L axis
Y = ((0, 0, -1), (0, 1, 0), (1, 0, 0))        # quarter turn about the U-D axis

def all_rotations():
    """Every rotation of a cube, found by combining X and Y turns until nothing new appears."""
    found = [((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    for r in found:
        for g in (X, Y):
            nr = matmul(g, r)
            if nr not in found:
                found.append(nr)
    return found                                   # 24 of them

def rotated_copy(sc, state, goal, r):
    """Rotate the whole sticker cube by matrix r and rename colours (as in V6)."""
    normals = [f[1] for f in FACES]
    face_to = [normals.index(apply(r, nv)) for nv in normals]
    nn = sc.n * sc.n
    new = bytearray(len(state))
    for i, (p, nv) in enumerate(sc.stickers):
        new[sc.index_of[(apply(r, p), apply(r, nv))]] = state[i]
    rename = {goal[f*nn]: goal[face_to[f]*nn] for f in range(6)}
    return bytes(rename[c] for c in new), [(face_to[m >> 1] << 1) | (m & 1) for m in range(12)]

def useful_rotations(model):
    """Keep one rotation for each different group of 6 edges it brings into the A slots."""
    k = model.n - 1
    slot_pos = {}
    for name in EDGE_NAMES:
        nv = [FACES[[f[0] for f in FACES].index(c)][1] for c in name]
        slot_pos[name] = tuple(k * (nv[0][i] + nv[1][i]) for i in range(3))
    a_slots = {slot_pos[n] for n in EDGE_NAMES[:6]}
    chosen, groups = [], []
    for r in all_rotations():
        group = frozenset(n for n in EDGE_NAMES if apply(r, slot_pos[n]) in a_slots)
        if group not in groups:
            groups.append(group); chosen.append(r)
    return chosen, groups

# ======================================================= search (V6 IDA*, V7 heuristic)
def solve(model, tables, scanned, rotations):
    goal = goal_for(model.sc, scanned)
    c = model.coords(scanned, goal)
    faces = "UDFBRL" if model.n == 3 else "URF"
    moves = [m for m in range(12) if "UDFBRL"[m >> 1] in faces]
    corners, mv = tables.corners, model
    edges_a = getattr(tables, "edges_a", None)
    copies, conj = [], []                          # V7: one A coordinate per rotated copy
    if model.n == 3:
        for r in rotations:
            st, cj = rotated_copy(model.sc, scanned, goal, r)
            copies.append(model.coords(st, goal)[2]); conj.append(cj)
    start = (c[0], c[1], tuple(copies))
    path, nodes = [], 0
    pos_move, flip_move, cp_move, co_move = mv.pos_move, mv.flip_move, mv.cp_move, mv.co_move

    def h(s):
        v = corners[s[0] * 2187 + s[1]]
        for e in s[2]:
            x = edges_a[e]
            if x > v:
                v = x
        return v

    def step(s, m):
        return (cp_move[s[0]*12 + m], co_move[s[1]*12 + m],
                tuple(edge_step(mv, e, cj[m]) for e, cj in zip(s[2], conj)))

    def search(s, g, bound, last, before):
        nonlocal nodes
        nodes += 1
        hv = h(s)
        if g + hv > bound:
            return g + hv
        if hv == 0:
            return True
        smallest = 999
        for m in moves:
            if not allowed(model, last, before, m):
                continue
            path.append(m)
            r = search(step(s, m), g + 1, bound, m, last)
            if r is True:
                return True
            path.pop()
            smallest = min(smallest, r)
        return smallest

    bound = h(start)
    while True:
        r = search(start, 0, bound, None, None)
        if r is True:
            return [model.MOVE_NAMES[m] for m in path], nodes
        bound = r

# ======================================================= demo
if __name__ == "__main__":
    models = {"2x2": CubieModel(2), "3x3": CubieModel(3)}
    tables = {k: Tables(m) for k, m in models.items()}
    rots, groups = useful_rotations(models["3x3"])
    print(f"{len(rots)} rotations bring a different group of 6 edges into the A slots:")
    for g in groups:
        print("  ", " ".join(n for n in EDGE_NAMES if n in g))
    # Order them so the first two are V6's (A itself, then B), then the rest.
    b_group = frozenset(EDGE_NAMES[6:])
    order = [0, groups.index(b_group)] + [i for i in range(len(rots)) if i not in (0, groups.index(b_group))]
    rots = [rots[i] for i in order]

    print("\nHow many rotated copies to use (deep 15-move test):")
    deep = DEEP_TESTS[1].split(": ")[1]
    m3 = models["3x3"]; sc3 = m3.sc.apply_seq(m3.sc.solved(), deep)
    best = None
    for k in (2, 3, 4, 6, len(rots)):
        t0 = time.time()
        sol, nodes = solve(m3, tables["3x3"], sc3, rots[:k])
        secs = time.time() - t0
        print(f"  {k:>2} copies: {nodes:>9,} positions visited, {secs:.2f}s")
        if best is None or secs < best[1]:
            best = (k, secs)
    k = best[0]
    print(f"Using {k} copies.\n")
    for test in TESTS + DEEP_TESTS:
        size, scramble = test.split(": ")
        model = models[size]
        scanned = model.sc.apply_seq(model.sc.solved(), scramble)
        t0 = time.time()
        sol, nodes = solve(model, tables[size], scanned, rots[:k])
        secs = time.time() - t0
        assert model.sc.apply_seq(scanned, " ".join(sol)) == goal_for(model.sc, scanned)
        print(f"{test}\n  {len(sol)} quarter turns, {nodes:>10,} positions visited, "
              f"{secs:.2f}s   {' '.join(sol)}")
