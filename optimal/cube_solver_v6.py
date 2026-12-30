"""
VERSION 6 - symmetry: one edge table does the work of two.

WHAT CHANGED FROM VERSION 5 (search for "V6"):
  V5 kept two edge tables: one for edges A (UR UF UL UB FR FL) and one for edges B
  (DR DF DL DB BR BL). But B is exactly where A ends up if you flip the whole cube
  upside down front-to-back (a 180 degree turn about the R-L axis, called "x2").

  So instead of a B table, V6 keeps a second, imaginary copy of the cube that is
  always the real cube seen upside down (a "conjugate"). Its A edges are the real
  cube's B edges, so the A table answers the question the B table used to answer.

    - When the real cube turns U, the upside-down copy turns D (and F <-> B swap;
      R and L stay, and clockwise stays clockwise).
    - At the start, the copy is made by physically rotating the scanned stickers by
      x2 and renaming the colours so the centres are back in place.

  Same answers, same number of positions visited, 42.6 MB less memory and one table
  fewer to build.
"""

import time, os
import numpy as np
from cube_solver_v4 import CubieModel, goal_for, allowed, FACES, TESTS
from cube_solver_v5 import bfs_table, DEEP_TESTS, P12_6

# ======================================================= V6: whole-cube rotations
def rotate_whole_cube(sc, state, goal, axis, quarter_turns):
    """Physically turn the whole cube, then rename colours so the centres match again.
    Returns the new sticker state and, for each face, which face it was moved to."""
    def rot(v):
        for _ in range(quarter_turns):
            c, d = (axis[1]*v[2]-axis[2]*v[1], axis[2]*v[0]-axis[0]*v[2], axis[0]*v[1]-axis[1]*v[0]), \
                   axis[0]*v[0]+axis[1]*v[1]+axis[2]*v[2]
            v = (-c[0] + axis[0]*d, -c[1] + axis[1]*d, -c[2] + axis[2]*d)
        return v
    normals = [f[1] for f in FACES]
    face_to = [normals.index(rot(nv)) for nv in normals]       # face f is carried to face face_to[f]
    nn = sc.n * sc.n
    new = bytearray(len(state))
    for i, (p, nv) in enumerate(sc.stickers):
        new[sc.index_of[(rot(p), rot(nv))]] = state[i]
    # Rename colours: the colour that belonged on face f now belongs on face face_to[f].
    rename = {goal[f*nn]: goal[face_to[f]*nn] for f in range(6)}
    return bytes(rename[c] for c in new), face_to

def conj_move_table(face_to):
    """If the real cube makes move m, the rotated copy makes this move instead."""
    return [(face_to[m >> 1] << 1) | (m & 1) for m in range(12)]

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
        corner_nb = lambda idx, m: cp_m[idx // 2187, m].astype(np.int64) * 2187 + co_m[idx % 2187, m]
        edge_nb = lambda idx, m: pos_m[idx >> 6, m].astype(np.int64) * 64 + ((idx & 63) ^ flip_m[idx >> 6, m])
        self.corners = bfs_table(40320 * 2187, solved[0] * 2187 + solved[1], corner_nb, moves,
                                 f"pdb_corners_{model.n}x{model.n}").tobytes()
        if model.n == 3:
            # V6: only the A table. (No pdb_edges_B any more.)
            self.edges_a = bfs_table(P12_6 * 64, solved[2], edge_nb, moves, "pdb_edges_A").tobytes()

def edge_step(model, a, m):
    p = a >> 6
    return model.pos_move[p*12 + m] * 64 + ((a & 63) ^ model.flip_move[p*12 + m])

# ======================================================= search (V5 IDA*, V6 state)
def solve(model, tables, scanned):
    goal = goal_for(model.sc, scanned)
    c = model.coords(scanned, goal)
    faces = "UDFBRL" if model.n == 3 else "URF"
    moves = [m for m in range(12) if "UDFBRL"[m >> 1] in faces]
    corners, mv = tables.corners, model
    if model.n == 3:
        edges_a = tables.edges_a
        # V6: build the upside-down copy and read its A edges.
        flipped, face_to = rotate_whole_cube(model.sc, scanned, goal, (1, 0, 0), 2)
        conj = conj_move_table(face_to)
        start = (c[0], c[1], c[2], model.coords(flipped, goal)[2])
    else:
        start = c
    path, nodes = [], 0

    def h(s):
        v = corners[s[0] * 2187 + s[1]]
        if model.n == 3:
            v = max(v, edges_a[s[2]], edges_a[s[3]])     # V6: the same table, looked up twice
        return v

    def step(s, m):
        cp, co = mv.cp_move[s[0]*12 + m], mv.co_move[s[1]*12 + m]
        if model.n == 2:
            return (cp, co)
        return (cp, co, edge_step(mv, s[2], m), edge_step(mv, s[3], conj[m]))   # V6: copy turns conj[m]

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
    t0 = time.time()
    models = {"2x2": CubieModel(2), "3x3": CubieModel(3)}
    tables = {k: Tables(m) for k, m in models.items()}
    print(f"setup (loading tables): {time.time()-t0:.1f}s, edge tables: 1 (V5 had 2)")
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
