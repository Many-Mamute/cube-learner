"""
Optimal lengths for the 100 test cubes, with the V14 solver.

  python prove.py --cubes 0:10 --minutes 300 --out proofs.jsonl

A random cube needs about 21 quarter turns, and each extra 2 moves take V14 roughly 90 times longer. So V14 is not asked
to FIND the answer when a short solution is already known (from the network): showing that nothing 2 moves shorter
exists proves it optimal, which is ~90 times cheaper than searching at full length. (All solutions of a cube are of
even length, or all of odd length, so 1 move shorter is impossible.)

Reads benchmarks/3x3-optimal.json ("scramble", "best": shortest known solution, "at_least": proven minimum) and writes one
line per cube: {"cube", "at_least", "best", "solution"}. It is optimal when at_least == best.
"""
import argparse, json, os, sys, time
import cube_solver_v14 as v14
from cube_solver_v4 import CubieModel, goal_for
from cube_solver_v6 import Tables

HERE = os.path.dirname(os.path.abspath(__file__))
CUBES = os.path.join(HERE, "..", "benchmarks", "3x3-optimal.json")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cubes", required=True, help="first:last, or a comma-separated list"); ap.add_argument("--minutes", type=float, default=300)
    ap.add_argument("--out", required=True); ap.add_argument("--up-to", type=int, default=20, help="longest length to rule out")
    a = ap.parse_args()
    out, t0 = os.path.abspath(a.out), time.time()
    os.chdir(HERE); os.makedirs("tables", exist_ok=True)
    model = CubieModel(3); Tables(model); states = v14.prepare(model)
    print(f"tables ready after {time.time() - t0:.0f}s", flush=True)
    with open(CUBES) as f:
        cubes = json.load(f)
    first, _, last = a.cubes.partition(":")
    todo = range(int(first), int(last)) if last else [int(x) for x in a.cubes.split(",")]
    # one length at a time for all cubes: the short searches are done first, so stopping early loses least
    lower = {i: max(cubes[i].get("at_least") or 0, 13) for i in todo}
    for i in todo:                                              # lengths of the right parity only
        lower[i] += (lower[i] - len(cubes[i]["scramble"].split())) % 2
    for length in range(13, a.up_to + 1):
        for i in todo:
            c = cubes[i]; best = c.get("best") or 99
            if lower[i] != length or length >= best:
                continue
            if time.time() - t0 > a.minutes * 60:
                sys.exit("out of time")
            t1 = time.time()
            scanned = model.sc.apply_seq(model.sc.solved(), c["scramble"])
            sol, nodes = v14.solve(model, scanned, states, copies=4, inverse=1, budgets=(length, length))
            if sol is None:
                lower[i] = length + 2; row = {"cube": i, "at_least": length + 2, "best": c.get("best"), "solution": c.get("solution")}
            else:
                assert model.sc.apply_seq(scanned, " ".join(sol)) == goal_for(model.sc, scanned)
                c["best"], c["solution"] = length, " ".join(sol)
                row = {"cube": i, "at_least": length, "best": length, "solution": c["solution"]}
            row.update(positions=nodes, seconds=round(time.time() - t1, 1))
            print(json.dumps(row), flush=True)
            with open(out, "a") as f:
                f.write(json.dumps(row) + "\n")

main()
