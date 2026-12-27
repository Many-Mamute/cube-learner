"""
Benchmark: how often to commit to a checkpoint (see cube_learner/subgoal.py).

Solves the same fixed cubes (benchmarks/<N>x<N>.json) with the ordinary beam search and with
checkpoint search under several look-ahead rules, with the same network, and writes the
solve rate, solution length and cubes scored per method. Read-only towards training: it only
loads a saved network.

  python -m cube_learner.subgoal_bench --weights path/to/model.pt --cubes 0-9 --methods all --out results.json
"""

import argparse, json, os, time
import numpy as np
import torch
from .engine import Cube
from .model import ValueNet, MLPNet
from .search import beam_solve
from .subgoal import checkpoint_solve, segment_len_fixed, segment_len_estimate, segment_len_margin

# name -> (look-ahead rule or None for the plain beam search, description)
METHODS = {
    "beam":        (None, "ordinary beam search, never commits (what the exams use)"),
    "fixed1":      (segment_len_fixed(1), "commit after every move (greedy)"),
    "fixed2":      (segment_len_fixed(2), "commit every 2 moves"),
    "fixed3":      (segment_len_fixed(3), "commit every 3 moves"),
    "fixed4":      (segment_len_fixed(4), "commit every 4 moves"),
    "fixed6":      (segment_len_fixed(6), "commit every 6 moves"),
    "fixed10":     (segment_len_fixed(10), "commit every 10 moves"),
    "estimate":    (segment_len_estimate(near=2, far=8, threshold=9.0),
                    "8 moves ahead while the estimate is 9+ (far), 2 when closer"),
    "margin":      (segment_len_margin(sure=2, unsure=8, min_margin=0.3),
                    "8 moves ahead when the best two next moves score within 0.3 (network unsure), else 2"),
}


def load_net(path, n):
    ck = torch.load(path, map_location="cpu")
    sd = ck["net"] if "net" in ck else ck
    if any(k.startswith("inp.") for k in sd):
        width = sd["out.weight"].shape[1]; blocks = len({k.split(".")[1] for k in sd if k.startswith("blocks.")})
        net = MLPNet(width, blocks)
    else:
        d = sd["embed.0.weight"].shape[0]; layers = len({k.split(".")[2] for k in sd if k.startswith("body.layers.")})
        net = ValueNet(d, layers)
    net.load_state_dict(sd); net.eval()
    return net


def cube_from(cube, scramble):
    pos, rot = cube.solved(1)
    for name in scramble.split():
        pos, rot = cube.apply(pos, rot, cube.move_index(name))
    return pos, rot


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--weights", required=True)
    ap.add_argument("--size", type=int, default=3)
    ap.add_argument("--cubes", default="0-9", help="benchmark indices, e.g. 0-9")
    ap.add_argument("--methods", default="all")
    ap.add_argument("--width", type=int, default=1000)
    ap.add_argument("--budget", type=int, default=600_000, help="max cubes scored per solve (checkpoint search)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    torch.set_num_threads(os.cpu_count() or 1)
    net, cube = load_net(a.weights, a.size), Cube(a.size)
    lo, hi = map(int, a.cubes.split("-"))
    with open(f"benchmarks/{a.size}x{a.size}.json") as f:
        scrambles = json.load(f)[lo:hi + 1]
    names = list(METHODS) if a.methods == "all" else a.methods.split(",")
    results = json.load(open(a.out)) if os.path.exists(a.out) else []
    done = {(r["method"], r["cube"]) for r in results}
    for name in names:
        rule = METHODS[name][0]
        for j, s in enumerate(scrambles, lo):
            if (name, j) in done:
                continue
            pos, rot = cube_from(cube, s)
            t, log = time.time(), []
            if rule is None:
                path, scored = beam_solve(net, cube, pos, rot, width=a.width, max_depth={3: 80, 4: 150, 5: 220}[a.size])
            else:
                path, scored = checkpoint_solve(net, cube, pos, rot, rule, width=a.width, budget=a.budget, log=log)
            r = {"method": name, "cube": j, "solved": path is not None, "moves": len(path) if path else None,
                 "scored": int(scored), "seconds": round(time.time() - t, 1),
                 "segments": len(log), "lookaheads": [x[2] for x in log]}
            if path is not None:                       # check the answer really solves the cube
                p, q = pos, rot
                for m in path:
                    p, q = cube.apply(p, q, m)
                assert cube.is_solved(p, q)[0], f"{name} cube {j}: wrong solution"
            results.append(r)
            print(f"{name:9s} cube {j:3d}: {'solved' if r['solved'] else 'FAILED':6s} moves={r['moves']} "
                  f"scored={r['scored']:,} {r['seconds']}s segments={r['segments']}", flush=True)
            json.dump(results, open(a.out, "w"), indent=0)
    summary(results)


def summary(results):
    print(f"\n{'method':9s} {'solved':>8s} {'avg moves':>10s} {'avg scored':>12s} {'avg s':>7s}")
    for name in METHODS:
        rs = [r for r in results if r["method"] == name]
        if not rs:
            continue
        ok = [r for r in rs if r["solved"]]
        print(f"{name:9s} {len(ok):>3d}/{len(rs):<4d} {np.mean([r['moves'] for r in ok]) if ok else float('nan'):>10.1f} "
              f"{np.mean([r['scored'] for r in rs]):>12,.0f} {np.mean([r['seconds'] for r in rs]):>7.1f}")


if __name__ == "__main__":
    main()
