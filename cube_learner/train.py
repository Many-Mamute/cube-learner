"""
Self-teaching cube solver: trains for a fixed time, saving progress, then stops.
Run again and it carries on from the last save. GitHub Actions runs it every 6 hours.

  python -m cube_learner.train --minutes 340

HOW IT LEARNS ("approximate value iteration", the DeepCubeA idea)
  - Make a batch of cubes scrambled by 0..K random moves.
  - For each, look at every cube one move away. The training answer is
        0                                    if the cube is solved
        1 + smallest estimate among them     otherwise
    using a FROZEN copy of the network for the estimates (it only updates when the
    real network has caught up - this keeps training stable).
  - Nudge the network towards those answers. Repeat.

CURRICULA (easy to hard)
  - Scramble depth: K starts at 1 and goes up by one each time the network can walk
    straight to solved from depth-K scrambles 85% of the time.
  - Cube size: 2x2 -> 3x3 -> 4x4 -> 5x5. It moves up when K reaches the size's cap
    AND the A* search solves 95% of fully random cubes of that size. A quarter of
    each batch keeps practising earlier sizes so it does not forget them.
"""

import argparse, json, os, time, math, subprocess
import numpy as np
import torch
from .engine import Cube
from .model import ValueNet
from .search import solve, estimate, optimal_length_2x2

SIZES = [2, 3, 4, 5]
DEPTH_CAP = {2: 14, 3: 30, 4: 50, 5: 70}
BATCH = {2: 512, 3: 256, 4: 128, 5: 64}
EVAL_NODES = {2: 20_000, 3: 30_000, 4: 20_000, 5: 15_000}
CKPT = "checkpoint"

def load_state():
    path = f"{CKPT}/state.json"
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {"size_index": 0, "kmax": {str(n): 1 for n in SIZES}, "steps": 0, "target_updates": 0,
            "train_seconds": 0.0, "runs": 0, "history": [], "evals": []}

def save(state, net, target, opt):
    os.makedirs(CKPT, exist_ok=True)
    torch.save({"net": net.state_dict(), "target": target.state_dict(), "opt": opt.state_dict()}, f"{CKPT}/model.pt.tmp")
    os.replace(f"{CKPT}/model.pt.tmp", f"{CKPT}/model.pt")
    with open(f"{CKPT}/state.json", "w") as f:
        json.dump(state, f)
    write_progress(state)
    if os.environ.get("PUSH_PROGRESS"):
        # share PROGRESS.md during the run (the model itself is committed once, at the end)
        for cmd in (["git", "add", "PROGRESS.md"], ["git", "commit", "-qm", "Progress update"],
                    ["git", "pull", "-q", "--rebase", "-X", "theirs"], ["git", "push", "-q"]):
            subprocess.run(cmd, capture_output=True)

def training_targets(target, cube, pos, rot):
    NP, NR = cube.neighbours(pos, rot)
    v = estimate(target, cube, NP, NR).reshape(len(pos), cube.M)
    y = (1.0 + v).min(1)
    y[cube.is_solved(pos, rot)] = 0.0
    return y

def greedy_rate(net, cube, k, rng, n=200):
    """Share of depth-k scrambles solved by always taking the move the network likes best."""
    pos, rot = cube.scramble(n, np.full(n, k), rng)
    done = cube.is_solved(pos, rot)
    for _ in range(2 * k + 2):
        if done.all():
            break
        NP, NR = cube.neighbours(pos, rot)
        v = estimate(net, cube, NP, NR).reshape(n, cube.M)
        best = v.argmin(1)
        idx = np.arange(n) * cube.M + best
        pos = np.where(done[:, None, None], pos, NP[idx]); rot = np.where(done[:, None], rot, NR[idx])
        done |= cube.is_solved(pos, rot)
    return float(done.mean())

def evaluate(net, cube, rng, count):
    """A* on fully random cubes. For the 2x2 also compare with the exact shortest length."""
    res = {"size": cube.n, "solved": 0, "count": count, "lengths": [], "optimal": [], "nodes": []}
    for _ in range(count):
        pos, rot = cube.scramble(1, np.array([100]), rng)
        path, nodes = solve(net, cube, pos, rot, max_nodes=EVAL_NODES[cube.n])
        res["nodes"].append(nodes)
        if path is not None:
            res["solved"] += 1; res["lengths"].append(len(path))
            if cube.n == 2:
                res["optimal"].append(optimal_length_2x2(cube, pos, rot))
    return res

def write_progress(state):
    n = SIZES[state["size_index"]]
    lines = ["# Cube learner progress", "",
             f"Updated {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())} · run {state['runs']} · "
             f"{state['steps']:,} training steps · {state['train_seconds']/3600:.1f} h of training", "",
             f"**Now learning: {n}x{n}**", "", "| Size | Scramble depth reached | Cap |", "|---|---|---|"]
    for s in SIZES:
        k = state["kmax"][str(s)]
        bar = "█" * round(10 * k / DEPTH_CAP[s]) + "░" * (10 - round(10 * k / DEPTH_CAP[s]))
        lines.append(f"| {s}x{s} | {bar} {k} | {DEPTH_CAP[s]} |")
    lines += ["", "## Tests on fully random cubes (A* search)", "",
              "| When (UTC) | Size | Solved | Avg moves | Avg optimal (2x2) | Avg positions searched |", "|---|---|---|---|---|---|"]
    for e in state["evals"][-12:][::-1]:
        L = f"{np.mean(e['lengths']):.1f}" if e["lengths"] else "-"
        O = f"{np.mean([o for o in e['optimal'] if o is not None]):.1f}" if e["optimal"] else "-"
        lines.append(f"| {e['time']} | {e['size']}x{e['size']} | {e['solved']}/{e['count']} | {L} | {O} | {int(np.mean(e['nodes'])):,} |")
    lines += ["", "## Training log (latest first)", "", "| When (UTC) | Size | Depth K | Loss | Steps/min |", "|---|---|---|---|---|"]
    for h in state["history"][-15:][::-1]:
        lines.append(f"| {h['time']} | {h['size']}x{h['size']} | {h['k']} | {h['loss']:.3f} | {h['rate']:.0f} |")
    lines += ["", "Moves count every single-layer quarter turn (inner slices included) as one move."]
    with open("PROGRESS.md", "w") as f:
        f.write("\n".join(lines) + "\n")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=340)
    ap.add_argument("--save-every", type=float, default=10, help="minutes")
    args = ap.parse_args()
    torch.set_num_threads(os.cpu_count() or 2)
    t_end = time.time() + args.minutes * 60
    state = load_state(); state["runs"] += 1
    net, target = ValueNet(), ValueNet()
    opt = torch.optim.Adam(net.parameters(), lr=3e-4)
    if os.path.exists(f"{CKPT}/model.pt"):
        ck = torch.load(f"{CKPT}/model.pt")
        net.load_state_dict(ck["net"]); target.load_state_dict(ck["target"]); opt.load_state_dict(ck["opt"])
    else:
        target.load_state_dict(net.state_dict())
    target.eval()
    cubes = {n: Cube(n) for n in SIZES}
    rng = np.random.default_rng(int(time.time()))
    last_save, t_run = time.time(), time.time()
    losses, steps_at_log, since_update, t_log = [], state["steps"], 0, time.time()

    while time.time() < t_end:
        n = SIZES[state["size_index"]]
        if state["size_index"] > 0 and rng.random() < 0.25:
            n = SIZES[rng.integers(0, state["size_index"])]       # keep practising smaller cubes
        cube, k = cubes[n], state["kmax"][str(n)]
        B = BATCH[n]
        depth = rng.integers(0, k + 1, B)
        pos, rot = cube.scramble(B, depth, rng)
        y = torch.from_numpy(training_targets(target, cube, pos, rot).astype(np.float32))
        pred = net(torch.from_numpy(cube.features(pos, rot)), n)
        loss = torch.nn.functional.mse_loss(pred, y)
        opt.zero_grad(); loss.backward(); opt.step()
        losses.append(loss.item()); state["steps"] += 1; since_update += 1

        # frozen copy catches up when training has settled (or every 2,000 steps at most)
        if since_update >= 500 and (np.mean(losses[-200:]) < 0.05 or since_update >= 2000):
            target.load_state_dict(net.state_dict()); state["target_updates"] += 1; since_update = 0

        if state["steps"] % 500 == 0:
            cur = SIZES[state["size_index"]]; ccube = cubes[cur]; ck = state["kmax"][str(cur)]
            rate = greedy_rate(net, ccube, ck, rng)
            mins = (time.time() - t_log) / 60
            state["history"].append({"time": time.strftime("%m-%d %H:%M", time.gmtime()), "size": cur, "k": ck,
                                     "loss": float(np.mean(losses[-500:])), "greedy": rate,
                                     "rate": (state["steps"] - steps_at_log) / max(mins, 1e-9)})
            state["history"] = state["history"][-300:]
            steps_at_log, t_log = state["steps"], time.time()
            print(f"step {state['steps']}: {cur}x{cur} K={ck} loss={np.mean(losses[-500:]):.3f} greedy={rate:.2f}", flush=True)
            if rate >= 0.85 and ck < DEPTH_CAP[cur]:
                state["kmax"][str(cur)] = ck + 1
            elif ck >= DEPTH_CAP[cur] and state["size_index"] < len(SIZES) - 1 and state["steps"] % 5000 == 0:
                e = evaluate(net, ccube, rng, 20)
                e["time"] = time.strftime("%m-%d %H:%M", time.gmtime()); state["evals"].append(e)
                if e["solved"] >= 0.95 * e["count"]:
                    state["size_index"] += 1
                    print(f"  -> moving up to {SIZES[state['size_index']]}x{SIZES[state['size_index']]}", flush=True)

        if time.time() - last_save > args.save_every * 60:
            state["train_seconds"] += time.time() - last_save; last_save = time.time()
            save(state, net, target, opt)

    # end of run: one test on random cubes of the current size, then save
    cur = SIZES[state["size_index"]]
    e = evaluate(net, cubes[cur], rng, 10 if cur > 2 else 30)
    e["time"] = time.strftime("%m-%d %H:%M", time.gmtime()); state["evals"].append(e)
    state["evals"] = state["evals"][-100:]
    state["train_seconds"] += time.time() - last_save
    save(state, net, target, opt)
    print("saved", flush=True)

if __name__ == "__main__":
    main()
