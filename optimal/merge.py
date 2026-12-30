"""Puts the results of prove.py (benchmarks/proofs/*.jsonl) and of network tests (walk3.py --exam --out) into
benchmarks/3x3-optimal.json. Every solution is replayed before it is believed.   python -m optimal.merge [more files]"""
import glob, json, sys
from cube_learner.walk3 import NAMES, from_names, solved

PATH = "benchmarks/3x3-optimal.json"
with open(PATH) as f:
    cubes = json.load(f)
for name in sorted(glob.glob("benchmarks/proofs/*.jsonl")) + sys.argv[1:]:
    with open(name) as f:
        for line in f:
            r = json.loads(line); c = cubes[r["cube"]]
            c["at_least"] = max(c.get("at_least") or 0, r.get("at_least") or 0)
            sol = r.get("solution")
            if sol and len(sol.split()) < (c.get("best") or 99):
                assert solved(from_names(c["scramble"] + " " + sol))[0], (name, r["cube"])
                c["best"], c["solution"] = len(sol.split()), sol
for i, c in enumerate(cubes):
    assert not c.get("best") or c["best"] >= c["at_least"], f"cube {i}: a solution shorter than the proven minimum"
    c["optimal"] = c["best"] if c.get("best") and c["best"] == c["at_least"] else None
with open(PATH, "w") as f:
    json.dump(cubes, f, indent=0)
done = [c["optimal"] for c in cubes if c["optimal"]]
print(f"{len(done)} of {len(cubes)} proven optimal" + (f", average {sum(done) / len(done):.2f}" if done else ""))
