"""
VERSION 14 - the optimal solver's search in C (ida_final.c), with everything from V2-V12.

WHAT CHANGED (search for "V14"):
  Python still reads the scan, builds and saves the tables, and works out the
  starting numbers. The search loop, which runs hundreds of millions of times,
  is ida_final.c, compiled to machine code. Because C makes each lookup cheap, the
  ideas that lost in Python (V7's extra rotated copies, V11's inverse lookups) are
  measured again here.

  Why C is faster: Python works out what every line means while running it
  (checking what kind of value each variable holds, creating a new object for every
  number). C is translated into the processor's own instructions before it runs,
  and a number is just bits in a register.
"""

import os, subprocess, time, random
import numpy as np
from array import array
from cube_solver_v4 import CubieModel, goal_for, EDGE_NAMES
from cube_solver_v6 import Tables
from cube_solver_v7 import useful_rotations, rotated_copy
from cube_solver_v9 import build_machine, BIG_TEST
from cube_solver_v11 import setup_inverse, G as INV
from cube_solver_v12 import build_move7, build_pdb7, solved_index7
import cube_solver_v10 as v10

T = "tables"

def prepare(model):
    """V14: write every table as raw bytes for C, and compile the C program."""
    machine, n_states = build_machine(model)
    files = {
        "sequence_machine.raw": machine.tobytes(),
        "cp_move.raw": model.cp_move.tobytes(), "co_move.raw": model.co_move.tobytes(),
    }
    pos, flip = build_move7(model)
    build_pdb7(model, pos, flip)
    v10.load_packed("pdb_corners_3x3")
    files["pos7.raw"] = pos.astype(np.int32).tobytes()
    files["flip7.raw"] = flip.astype(np.uint8).tobytes()
    mc = bytearray()
    for cp, co, ep, eo in model.move_cubies:
        mc += bytes(cp) + bytes(co) + bytes(ep) + bytes(eo)
    files["move_cubies.raw"] = bytes(mc)
    setup_inverse(model)
    files["x2_slots.raw"] = bytes(INV["S"])
    for name, data in files.items():
        with open(f"{T}/{name}", "wb") as f:
            f.write(data)
    if not os.path.exists("ida_final") or os.path.getmtime("ida_final") < os.path.getmtime("ida_final.c"):
        subprocess.run(["gcc", "-O3", "-march=native", "-pthread", "-o", "ida_final", "ida_final.c"], check=True)
    return n_states

def ordered_rotations(model):
    rots, groups = useful_rotations(model)
    b = groups.index(frozenset(EDGE_NAMES[6:]))
    return [rots[0], rots[b]] + [r for i, r in enumerate(rots) if i not in (0, b)]

def solve(model, scanned, n_states, copies=2, inverse=1, threads=os.cpu_count(), budgets=()):
    """budgets: (first, last) length to try, in steps of 2 (see ida_final.c); then the answer can be None."""
    goal = goal_for(model.sc, scanned)
    c = model.coords(scanned, goal)
    args = ["./ida_final", T, str(threads), str(inverse), str(n_states), str(c[0]), str(c[1]), str(copies)]
    for r in ordered_rotations(model)[:copies]:
        st, cj = rotated_copy(model.sc, scanned, goal, r)
        cp, co, ep, eo = model.read(st, goal)
        args += [str(solved_index7(ep, eo))] + [str(x) for x in cj]
    cp, co, ep, eo = model.read(scanned, goal)
    args += [str(x) for x in list(cp) + list(co) + list(ep) + list(eo) + list(budgets)]
    out = subprocess.run(args, capture_output=True, text=True, check=True).stdout.split("\n")
    if out[0].strip() == "none":
        return None, int(out[1])
    return [model.MOVE_NAMES[int(x)] for x in out[0].split()], int(out[1])

TESTS = [BIG_TEST,
         "3x3: U F' R2 D B L' U2 R F' D' L B2 R' U",
         "3x3: B L' D2 F R' U L2 B' D R U2 F' L D'"]

if __name__ == "__main__":
    model = CubieModel(3)
    Tables(model)
    n = prepare(model)
    for test in TESTS:
        scramble = test.split(": ")[1]
        scanned = model.sc.apply_seq(model.sc.solved(), scramble)
        print(test, flush=True)
        for k, inv in ((2, 0), (2, 1), (4, 1)):
            t0 = time.time()
            sol, nodes = solve(model, scanned, n, k, inv)
            secs = time.time() - t0
            assert model.sc.apply_seq(scanned, " ".join(sol)) == goal_for(model.sc, scanned)
            print(f"  {k} copies, inverse {'on ' if inv else 'off'}: {len(sol)} quarter turns, {nodes:>13,} positions, "
                  f"{secs:7.2f}s   {' '.join(sol)}", flush=True)
