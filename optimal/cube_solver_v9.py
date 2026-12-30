"""
VERSION 9 - the search loop in C.

WHAT CHANGED FROM VERSION 8 (search for "V9"):
  Python still reads the scan, builds the tables and works out the starting numbers.
  The part that runs millions of times (IDA*) is now ida_search.c, compiled to
  machine code. Same algorithm, same tables, same answers.

  Because C makes each lookup cheap, V7's idea (more rotated copies of the edge
  table) is tested again here: in Python it lost, in C it may win.

  Python only hands C a few numbers on the command line: the corner numbers and,
  for each rotated copy, its edge number and how it maps the 12 moves.
"""

import os, subprocess, time
from array import array
import numpy as np
from cube_solver_v4 import CubieModel, goal_for
from cube_solver_v6 import Tables
from cube_solver_v7 import useful_rotations, rotated_copy, EDGE_NAMES

TABLES = "tables"

def prepare(model):
    """V9: write the tables as raw bytes for C, and compile the C program if needed."""
    raw = {"cp_move": model.cp_move, "co_move": model.co_move,
           "pos_move": model.pos_move, "flip_move": model.flip_move}
    for name, arr in raw.items():
        path = f"{TABLES}/{name}.raw"
        if not os.path.exists(path):
            with open(path, "wb") as f:
                arr.tofile(f)
    for name in ("pdb_corners_3x3", "pdb_edges_A"):
        path = f"{TABLES}/{name}.raw"
        if not os.path.exists(path):
            np.load(f"{TABLES}/{name}.npy").tofile(path)
    if not os.path.exists("ida_search") or os.path.getmtime("ida_search") < os.path.getmtime("ida_search.c"):
        subprocess.run(["gcc", "-O3", "-march=native", "-pthread", "-o", "ida_search", "ida_search.c"], check=True)

def ordered_rotations(model):
    rots, groups = useful_rotations(model)
    b = groups.index(frozenset(EDGE_NAMES[6:]))
    return [rots[0], rots[b]] + [r for i, r in enumerate(rots) if i not in (0, b)]

def solve(model, scanned, copies=2, threads=os.cpu_count()):
    goal = goal_for(model.sc, scanned)
    c = model.coords(scanned, goal)
    args = ["./ida_search", TABLES, str(threads), str(c[0]), str(c[1]), str(copies)]
    for r in ordered_rotations(model)[:copies]:
        st, cj = rotated_copy(model.sc, scanned, goal, r)
        args += [str(model.coords(st, goal)[2])] + [str(x) for x in cj]
    out = subprocess.run(args, capture_output=True, text=True, check=True).stdout.split("\n")
    moves = [model.MOVE_NAMES[int(x)] for x in out[0].split()]
    return moves, int(out[1])

TESTS = ["3x3: R U F' L2 D B' R2 U' F D2 L'",
         "3x3: F2 R' U L D' B2 R F U2 L' B D",
         "3x3: U R2 F B' L D2 R' F2 U' L B D'",
         "3x3: R' U2 L F' D B2 R U' F2 L' D R2 B'"]

if __name__ == "__main__":
    model = CubieModel(3)
    Tables(model)                                  # makes sure the .npy tables exist
    prepare(model)
    first = model.sc.apply_seq(model.sc.solved(), TESTS[1].split(": ")[1])
    print("How many rotated copies, in C (15-move test, 2 threads):")
    for k in (2, 4, 6, 12, 24):
        t0 = time.time(); sol, nodes = solve(model, first, k); secs = time.time() - t0
        print(f"  {k:>2} copies: {nodes:>10,} positions visited, {secs:.2f}s")
    print()
    for test in TESTS:
        scramble = test.split(": ")[1]
        scanned = model.sc.apply_seq(model.sc.solved(), scramble)
        print(test)
        for k, th in ((2, 1), (2, 2), (6, 2)):
            t0 = time.time()
            sol, nodes = solve(model, scanned, k, th)
            secs = time.time() - t0
            assert model.sc.apply_seq(scanned, " ".join(sol)) == goal_for(model.sc, scanned)
            print(f"  {k} copies, {th} thread(s): {len(sol)} quarter turns, {nodes:>12,} positions, "
                  f"{secs:6.2f}s, {nodes/max(secs,1e-9)/1e6:5.1f}M positions/s   {' '.join(sol)}")

# --- The saved V9 file lacks these three names that V10-V14 import. Rebuilt 30 Dec 2026.
BIG_TEST = "3x3: F2 R' U L D' B2 R F U2 L' B D"

def start_state(*a):
    raise NotImplementedError("only used by the Python versions V10-V11")

def build_machine(model):
    """Which quarter turns may follow which (state x 12 -> next state, or -1 = banned). Per axis only one way of
    writing each result is kept: first face first, half turns as two clockwise turns, never a turn and its undo.
    Every position keeps at least one shortest sequence, so solutions stay optimal."""
    axis_of = {"U": 0, "D": 0, "F": 1, "B": 1, "R": 2, "L": 2}; second = "DBL"
    states, todo = {None: 0}, [None]
    rows = []
    while todo:
        s = todo.pop(0); row = []
        for name in model.MOVE_NAMES:
            ax, b, d = axis_of[name[0]], int(name[0] in second), 3 if name.endswith("'") else 1
            p = list(s[1]) if s and s[0] == ax else [0, 0]
            if b == 0 and p[1]: row.append(-1); continue          # first face after the second: other order kept
            if p[b] and not (p[b] == 1 and d == 1): row.append(-1); continue
            p[b] += d
            t = (ax, tuple(p))
            if t not in states: states[t] = len(states); todo.append(t)
            row.append(states[t])
        rows.append(row)
    return array("i", [x for r in rows for x in r]), len(rows)
