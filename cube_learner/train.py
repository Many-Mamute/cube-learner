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
  - Cube size: 2x2 -> 3x3 -> 4x4 -> 5x5. It moves up only once the size is MASTERED
    (see exam_verdict): 99 of the 100 benchmark cubes solved, and solutions that have
    stopped getting shorter over three exams spread across a day or more of training.

SPEED-UP: ANSWER REUSE
  Working out training answers (scoring every neighbour with the frozen network) is
  ~75-90% of the cost of a step. Those answers cannot change until the frozen copy is
  updated, so each answer is kept in a pool and trained on about REUSE times instead
  of once. The pool is emptied whenever the frozen copy updates. A quarter of
    each batch keeps practising earlier sizes so it does not forget them.
"""

import argparse, json, os, time, math, subprocess
import numpy as np
import torch
from .engine import Cube
from .model import ValueNet, make_net
from .search import solve, beam_solve, estimate, optimal_length_2x2

SIZES = [2, 3, 4, 5]
DEPTH_CAP = {2: 14, 3: 30, 4: 50, 5: 70}
BATCH = {2: 512, 3: 256, 4: 128, 5: 64}
MIN_HOURS_AT_CAP = 3.0   # hours at a size's depth cap before its first exam
EXAM_CUBES, EXAM_MISSES = 100, 1                # an exam is every benchmark cube; at most 1 may go unsolved
EXAM_GAP_H, EXAM_RETRY_H = 12.0, 6.0            # training hours at the cap between exams (after a pass / a fail)
EXAM_GAIN = 0.5          # "still improving" = the last two exams beat all earlier ones by this many moves on average
REUSE = int(os.environ.get("REUSE", 4))
EVAL_NODES = {2: 20_000, 3: 30_000, 4: 20_000, 5: 15_000}
BEAM_WIDTH = {3: 1000, 4: 500, 5: 300}     # beam search for 3x3 and up
BEAM_DEPTH = {3: 80, 4: 150, 5: 220}
VARIANT = os.environ.get("VARIANT", "main")
# IMPROVED=1 turns on three changes from the 20 Dec diagnosis (see IMPROVEMENTS.md). Variants without it
# train exactly as before, so they serve as the comparison.
IMPROVED = os.environ.get("IMPROVED") == "1"
# SAME_CENTRES=1: same-coloured centres count as interchangeable (see IMPROVEMENTS.md, 28 Dec). Only for a variant
# trained that way from the start: older models learned the other labelling.
SAME_CENTRES = os.environ.get("SAME_CENTRES") == "1"
REHEARSE = 0.10 if IMPROVED else 0.25          # share of batches spent on smaller, already-learned sizes
MIN_DEPTH_GAP, MAX_K_STEPS = 0.3, 15_000       # curriculum: see depth_gap()
CKPT = f"checkpoint/{VARIANT}"
MAX_SIZE = int(os.environ.get("MAX_SIZE", 5))  # a variant that masters this size stays on it instead of moving up
PAUSED = {"main": "30 Dec", "mlp": "30 Dec", "mlp-improved": "30 Dec"}     # only for the note in PROGRESS.md

def load_state():
    if os.environ.get("PUSH_PROGRESS"):
        restore_models()
    if VARIANT == "main" and os.path.exists("checkpoint/state.json"):
        os.makedirs(CKPT, exist_ok=True)                     # older layout: one model at checkpoint/
        for f in ("state.json", "model.pt"):
            if os.path.exists(f"checkpoint/{f}"):
                os.replace(f"checkpoint/{f}", f"{CKPT}/{f}")
    path = f"{CKPT}/state.json"
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {"size_index": 0, "kmax": {str(n): 1 for n in SIZES}, "steps": 0, "target_updates": 0,
            "train_seconds": 0.0, "runs": 0, "history": [], "evals": [],
            "cap_seconds": {str(n): 0.0 for n in SIZES}}

def model_config(net):
    return {"format_version": 1, "arch": "mlp" if net.heads == 0 else "transformer", "d_model": net.d, "layers": net.layers, "heads": net.heads,
            "features": "per piece: current position/k (3), home position/k (3), rotation matrix (9, row-major), "
                        "type one-hot corner/edge/centre (3); see FORMAT.md",
            "same_centres": SAME_CENTRES,
            "output": "estimated quarter turns left (every single-layer quarter turn = 1)"}

_last_model_push = 0.0

def save(state, net, target, opt, final=False):
    os.makedirs(CKPT, exist_ok=True)
    # portable copies: plain numbers + a description, readable without this code (see FORMAT.md)
    np.savez(f"{CKPT}/weights.npz", **{k: v.detach().numpy() for k, v in net.state_dict().items()})
    with open(f"{CKPT}/model_config.json", "w") as f:
        json.dump(model_config(net), f, indent=1)
    torch.save({"net": net.state_dict(), "target": target.state_dict(), "opt": opt.state_dict()}, f"{CKPT}/model.pt.tmp")
    os.replace(f"{CKPT}/model.pt.tmp", f"{CKPT}/model.pt")
    with open(f"{CKPT}/state.json", "w") as f:
        json.dump(state, f)
    write_progress(state)
    if os.environ.get("PUSH_PROGRESS"):
        push_all(sum(p.numel() for p in net.parameters()), final)

def push_all(n_weights, final=False):
    """Push the model files and the progress pages."""
    # big networks (the plain-network trial: ~90 MB of files) push their model files once an
    # hour and at the end of the run, not every 10 min, so GitHub isn't flooded with old copies
    global _last_model_push
    if final or n_weights <= 2_000_000 or time.time() - _last_model_push > 3600:
        push_models(); _last_model_push = time.time()
    # share progress and the small state file during the run
    for cmd in (["git", "add", "PROGRESS.md", "progress", "benchmarks", f"{CKPT}/state.json", f"{CKPT}/model_config.json"], ["git", "commit", "-qm", "Progress update"],
                ["git", "pull", "-q", "--rebase", "--autostash", "-X", "theirs"], ["git", "push", "-q"]):
        subprocess.run(cmd, capture_output=True)

MODEL_FILES = ["model.pt", "weights.npz", "model_config.json", "state.json"]

def push_models():
    """Save the model files as a single commit on branch models-<variant>, replacing the last one.
    Keeping them off main stops the repository growing by megabytes every run. A separate git
    index is used so the training checkout is not touched."""
    env = dict(os.environ, GIT_INDEX_FILE=f"/tmp/models-index-{VARIANT}")
    run = lambda *c: subprocess.run(c, capture_output=True, text=True, env=env)
    run("git", "read-tree", "--empty")
    for f in MODEL_FILES:
        if os.path.exists(f"{CKPT}/{f}"):
            h = run("git", "hash-object", "-w", f"{CKPT}/{f}").stdout.strip()
            run("git", "update-index", "--add", "--cacheinfo", f"100644,{h},{CKPT}/{f}")
    tree = run("git", "write-tree").stdout.strip()
    commit = run("git", "commit-tree", tree, "-m", f"{VARIANT} model {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}").stdout.strip()
    if commit:
        run("git", "push", "-q", "-f", "origin", f"{commit}:refs/heads/models-{VARIANT}")

def restore_models():
    """Fetch the latest saved model of this variant from branch models-<variant>, if there is one."""
    r = subprocess.run(["git", "fetch", "-q", "--depth", "1", "origin", f"models-{VARIANT}"], capture_output=True)
    if r.returncode != 0:
        return False
    os.makedirs(CKPT, exist_ok=True)
    for f in MODEL_FILES:
        b = subprocess.run(["git", "show", f"FETCH_HEAD:{CKPT}/{f}"], capture_output=True)
        if b.returncode == 0:
            with open(f"{CKPT}/{f}", "wb") as out:
                out.write(b.stdout)
    print(f"restored {VARIANT} from branch models-{VARIANT}", flush=True)
    return True

def training_targets(target, cube, pos, rot, net=None):
    """1 + estimated moves left of the best neighbour (0 if solved).
    With `net` (IMPROVED): the learning network CHOOSES the best neighbour and the frozen copy SCORES it
    (the "double estimate" of Double DQN). Taking the minimum of 18 noisy guesses from one network
    is biased low, which is why the 3x3 estimates flattened out at ~10-12 moves; choosing with one
    network and scoring with the other removes most of that bias."""
    NP, NR = cube.neighbours(pos, rot)
    v = estimate(target, cube, NP, NR).reshape(len(pos), cube.M)
    if net is None:
        y = (1.0 + v).min(1)
    else:
        pick = estimate(net, cube, NP, NR).reshape(len(pos), cube.M).argmin(1)
        y = 1.0 + v[np.arange(len(pos)), pick]
    y[cube.is_solved(pos, rot)] = 0.0
    return y

def depth_gap(net, cube, k, rng, n=200):
    """How much further the network thinks depth-k scrambles are than depth-(k-2) ones. If it is near
    zero the network can no longer tell them apart, so going deeper would only train on guesses."""
    a = cube.scramble(n, np.full(n, k), rng); b = cube.scramble(n, np.full(n, max(k - 2, 0)), rng)
    return float(estimate(net, cube, *a).mean() - estimate(net, cube, *b).mean())

def greedy_rate(net, cube, k, rng, n=None):
    """Share of depth-k scrambles solved by always taking the move the network likes best."""
    n = n or {2: 200, 3: 200, 4: 100, 5: 50}[cube.n]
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

def benchmark(cube):
    """A fixed list of 100 random 100-move scrambles per size, saved as move names, so every
    version of the program (and any future engine) is tested on exactly the same cubes."""
    path = f"benchmarks/{cube.n}x{cube.n}.json"
    if not os.path.exists(path):
        r = np.random.default_rng(1000 + cube.n)
        os.makedirs("benchmarks", exist_ok=True)
        with open(path, "w") as f:
            json.dump([" ".join(cube.move_name(int(m)) for m in r.integers(0, cube.M, 100)) for _ in range(100)], f, indent=0)
    with open(path) as f:
        return json.load(f)

def solve_benchmark(net, cube, scramble, res):
    """Solve one benchmark cube and add the outcome to res."""
    res["count"] += 1
    pos, rot = cube.solved(1)
    for name in scramble.split():
        pos, rot = cube.apply(pos, rot, cube.move_index(name))
    if cube.n == 2:                                 # A* on the 2x2: near-optimal, compared with the exact length
        path, nodes = solve(net, cube, pos, rot, max_nodes=EVAL_NODES[cube.n])
    else:                                           # beam search on bigger cubes (see search.beam_solve)
        path, nodes = beam_solve(net, cube, pos, rot, width=BEAM_WIDTH[cube.n], max_depth=BEAM_DEPTH[cube.n])
    res["nodes"].append(nodes)
    if path is not None:
        res["solved"] += 1; res["lengths"].append(len(path))
        if cube.n == 2:
            res["optimal"].append(optimal_length_2x2(cube, pos, rot))

def new_result(n):
    return {"size": n, "solved": 0, "count": 0, "lengths": [], "optimal": [], "nodes": []}

def exam_due(state, n):
    """Time to start an exam for the current size n?"""
    cap = state["cap_seconds"][str(n)] / 3600
    if state["kmax"][str(n)] < DEPTH_CAP[n] or cap < MIN_HOURS_AT_CAP:
        return False
    past = state["exams"].get(str(n), [])
    return not past or cap - past[-1]["cap_h"] >= (EXAM_GAP_H if past[-1]["passed"] else EXAM_RETRY_H)

def exam_chunk(state, net, cube, max_minutes=8):
    """Work through the exam in short chunks (no training in between), so saves keep happening and an exam
    cut off by the end of a run carries on in the next one. Stops early once too many cubes are missed.
    Returns True when the exam is finished."""
    e = state["exam"]
    t_stop = time.time() + max_minutes * 60
    while e["count"] < EXAM_CUBES and e["count"] - e["solved"] <= EXAM_MISSES:
        if time.time() > t_stop:
            return False
        solve_benchmark(net, cube, benchmark(cube)[e["count"]], e)
    return True

def exam_verdict(exams):
    """Mastered = the latest exam is passed (99+/100) AND the solutions are as short as this network gets:
    2x2: within 0.1 move of the exact optimum; bigger cubes: three exams passed, with the last two no more
    than EXAM_GAIN moves better than the best before them. Same 100 cubes each time, so averages compare."""
    if not exams or not exams[-1]["passed"]:
        return False
    if exams[-1].get("avg_optimal") is not None:
        return exams[-1]["avg"] - exams[-1]["avg_optimal"] <= 0.1
    avgs = [x["avg"] for x in exams if x["passed"]]
    return len(avgs) >= 3 and min(avgs[:-2]) - min(avgs[-2:]) < EXAM_GAIN

def finish_exam(state, n):
    """Record the finished exam; move up a size if n is now mastered."""
    e = state.pop("exam")
    e["time"] = time.strftime("%m-%d %H:%M", time.gmtime()); state["evals"].append(e)
    known = [o for o in e["optimal"] if o is not None]
    exams = state["exams"].setdefault(str(n), [])
    exams.append({"time": e["time"], "cap_h": state["cap_seconds"][str(n)] / 3600, "solved": e["solved"], "count": e["count"],
                  "passed": e["count"] == EXAM_CUBES and e["count"] - e["solved"] <= EXAM_MISSES,
                  "avg": float(np.mean(e["lengths"])) if e["lengths"] else None,
                  "avg_optimal": float(np.mean(known)) if known else None})
    print(f"exam {n}x{n}: {exams[-1]}", flush=True)
    if exam_verdict(exams):
        state["mastered"].append(n)
        if state["size_index"] < len(SIZES) - 1 and SIZES[state["size_index"] + 1] <= MAX_SIZE:
            state["size_index"] += 1
        print(f"  -> {n}x{n} mastered", flush=True)

def apply_mastery_rule(state):
    """States saved before the exam rule (22 Dec) go back to the first size not mastered under it. The 2x2
    counts as mastered for them (100/100 at optimal length in every check). Depths and weights are kept;
    the model as it was is also saved on branch models-<variant>-before-mastery."""
    if "mastered" in state:
        return
    old = state["size_index"]
    state["mastered"], state["exams"] = ([2] if old > 0 else []), {}
    state["size_index"] = min(old, 1)
    if old > 1:
        print(f"back from {SIZES[old]}x{SIZES[old]} to the 3x3 until it is mastered", flush=True)
        if os.environ.get("PUSH_PROGRESS"):
            src = f"models-{VARIANT}"
            subprocess.run(["git", "fetch", "-q", "--depth", "1", "origin", src], check=True)
            subprocess.run(["git", "push", "-q", "-f", "origin", f"FETCH_HEAD:refs/heads/{src}-before-mastery"], check=True)

def evaluate(net, cube, rng, count, max_minutes=15):
    """A* on the fixed benchmark cubes. For the 2x2 also compare with the exact shortest length."""
    res = new_result(cube.n)
    t_stop = time.time() + max_minutes * 60
    for scramble in benchmark(cube)[:count]:
        if time.time() > t_stop:
            break                                       # keep the run inside GitHub's 6-hour limit
        solve_benchmark(net, cube, scramble, res)
    return res

def write_progress(state):
    n = SIZES[state["size_index"]]
    lines = ["# Cube learner progress", "",
             f"Updated {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())} · run {state['runs']} · "
             f"{state['steps']:,} training steps · {state['train_seconds']/3600:.1f} h of training", "",
             f"**Now learning: {n}x{n}**", "", "| Size | Scramble depth reached | Cap | Time at cap (needs 3 h) |", "|---|---|---|---|"]
    for s in SIZES:
        k = state["kmax"][str(s)]
        bar = "█" * round(10 * k / DEPTH_CAP[s]) + "░" * (10 - round(10 * k / DEPTH_CAP[s]))
        lines.append(f"| {s}x{s} | {bar} {k} | {DEPTH_CAP[s]} | {state.get('cap_seconds', {}).get(str(s), 0)/3600:.1f} h |")
    lines += ["", "## Mastery exams", "", f"To move up: {EXAM_CUBES - EXAM_MISSES}/{EXAM_CUBES} random cubes solved, and solutions no longer "
              f"getting shorter over 3 exams at least {EXAM_GAP_H:.0f} training hours apart. An exam stops early at {EXAM_MISSES + 1} misses.", "",
              "| When (UTC) | Size | Solved | Avg moves | Passed |", "|---|---|---|---|---|"]
    if state.get("exam"):
        lines.append(f"| in progress | {state['exam']['size']}x{state['exam']['size']} | {state['exam']['solved']}/{state['exam']['count']} so far | - | - |")
    for s, x in sorted(((s, x) for s, xs in state.get("exams", {}).items() for x in xs), key=lambda t: t[1]["time"])[-12:][::-1]:
        avg = f"{x['avg']:.1f}" if x["avg"] is not None else "-"
        lines.append(f"| {x['time']} | {s}x{s} | {x['solved']}/{x['count']} | {avg} | {'yes' if x['passed'] else 'no'} |")
    lines += ["", "## Tests on fully random cubes (A* on the 2x2, beam search on bigger cubes)", "",
              "| When (UTC) | Size | Solved | Avg moves | Avg optimal (2x2) | Avg positions searched |", "|---|---|---|---|---|---|"]
    for e in state["evals"][-12:][::-1]:
        L = f"{np.mean(e['lengths']):.1f}" if e["lengths"] else "-"
        O = f"{np.mean([o for o in e['optimal'] if o is not None]):.1f}" if e["optimal"] else "-"
        lines.append(f"| {e['time']} | {e['size']}x{e['size']} | {e['solved']}/{e['count']} | {L} | {O} | {int(np.mean(e['nodes'])):,} |")
    lines += ["", "## Training log (latest first)", "", "| When (UTC) | Size | Depth K | Loss | Steps/min | Est. moves left, random cube |", "|---|---|---|---|---|---|"]
    for h in state["history"][-15:][::-1]:
        lines.append(f"| {h['time']} | {h['size']}x{h['size']} | {h['k']} | {h['loss']:.3f} | {h['rate']:.0f} | {h['rand_est']:.1f} |" if "rand_est" in h else
                     f"| {h['time']} | {h['size']}x{h['size']} | {h['k']} | {h['loss']:.3f} | {h['rate']:.0f} | - |")
    lines += ["", "Moves count every single-layer quarter turn (inner slices included) as one move."]
    lines[0] = f"# Cube learner progress: variant `{VARIANT}`"
    os.makedirs("progress", exist_ok=True)
    with open(f"progress/{VARIANT}.md", "w") as f:
        f.write("\n".join(lines) + "\n")
    write_summary()

def write_summary():
    """PROGRESS.md: one line per variant, from every variant's saved state."""
    rows = ["# Cube learner progress", "",
            f"Updated {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}. Several variants train side by side; "
            "tap a name for its details.", "",
            "| Variant | Settings | Learning | Depth reached | Steps | Hours | Latest test |", "|---|---|---|---|---|---|---|"]
    for v in sorted(os.listdir("checkpoint")) if os.path.isdir("checkpoint") else []:
        path = f"checkpoint/{v}/state.json"
        if not os.path.exists(path):
            continue
        with open(path) as f:
            st = json.load(f)
        n = SIZES[st["size_index"]]
        depth = st.get("depth_note") or " · ".join(f"{s}x{s}: {st['kmax'][str(s)]}/{DEPTH_CAP[s]}" for s in SIZES if st["kmax"][str(s)] > 1 or s == n)
        e = st["evals"][-1] if st["evals"] else None
        test = f"{e['size']}x{e['size']} {e['solved']}/{e['count']} solved" if e else "-"
        if e and e.get("gap") is not None:
            test += f", at most {e['gap']:.2f} moves above optimal"
        note = f"PAUSED {PAUSED[v]} (3x3 first) - " if v in PAUSED else ""
        rows.append(f"| [{v}](progress/{v}.md) | {note}{st.get('settings', '')} | {n}x{n} | {depth} | {st['steps']:,} | "
                    f"{st['train_seconds']/3600:.1f} | {test} |")
    with open("PROGRESS.md", "w") as f:
        f.write("\n".join(rows) + "\n")

def end_time(minutes):
    """When this run stops training, or None if it only had to wait."""
    t_end = time.time() + minutes * 60
    if os.environ.get("PUSH_PROGRESS"):
        # Runs should finish just before 00:30, 06:30, 12:30 or 18:30 UTC (Campante's awake hours).
        # A run that started late (e.g. queued behind another) trains only until the next of those.
        now = time.gmtime()
        mins_now = now.tm_hour * 60 + now.tm_min
        ends = [h * 60 + 30 - 25 for h in (0, 6, 12, 18, 24, 30)]      # 30 = 06:30 tomorrow, for starts after 23:45; 25 min left for the end-of-run tests (up to 21 min) and save
        nxt = min(e for e in ends if e > mins_now + 20)
        t_end = min(t_end, time.time() + (nxt - mins_now) * 60)
        if t_end - time.time() < 20 * 60:
            # too close to a finish time: wait it out so the next run starts after it
            print("too close to the next finish time; waiting for it to pass", flush=True)
            time.sleep(max(0, t_end - time.time()) + 15 * 60)
            return None
        print(f"training for {(t_end - time.time()) / 60:.0f} minutes", flush=True)
    return t_end

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=340)
    ap.add_argument("--save-every", type=float, default=10, help="minutes")
    args = ap.parse_args()
    torch.set_num_threads(os.cpu_count() or 2)
    t_end = end_time(args.minutes)
    if t_end is None:
        return
    state = load_state(); state["runs"] += 1
    state.setdefault("cap_seconds", {str(n): 0.0 for n in SIZES})
    apply_mastery_rule(state)
    extra = ", improved targets/curriculum" if IMPROVED else ""
    extra += ", same-coloured centres interchangeable" if SAME_CENTRES else ""
    state["settings"] = (f"plain network, width {os.environ.get('MLP_WIDTH', 512)}, blocks {os.environ.get('MLP_BLOCKS', 2)}, reuse {REUSE}"
                         if os.environ.get("ARCH") == "mlp" else
                         f"width {os.environ.get('D_MODEL', 96)}, layers {os.environ.get('LAYERS', 3)}, reuse {REUSE}") + extra
    pools = {}                                                     # size -> (pos, rot, answers)
    net, target = make_net(), make_net()
    opt = torch.optim.Adam(net.parameters(), lr=3e-4)
    if os.path.exists(f"{CKPT}/model.pt"):
        ck = torch.load(f"{CKPT}/model.pt")
        # keep every saved weight whose shape still fits, so a changed network keeps what it learned
        own = net.state_dict()
        keep = {k: v for k, v in ck["net"].items() if k in own and own[k].shape == v.shape}
        net.load_state_dict(keep, strict=False)
        tk = {k: v for k, v in ck["target"].items() if k in own and own[k].shape == v.shape}
        target.load_state_dict(tk, strict=False)
        if len(keep) == len(own) == len(ck["net"]):
            opt.load_state_dict(ck["opt"])
        else:
            print(f"network changed: kept {len(keep)}/{len(own)} weight tensors", flush=True)
            if os.environ.get("ARCH") == "mlp" and len(keep) < len(own):
                # a resized trial network starts over completely, so its progress stays comparable
                print("trial network resized: starting its curriculum from the beginning", flush=True)
                settings = state["settings"]
                state.clear()
                state.update({"size_index": 0, "kmax": {str(n): 1 for n in SIZES}, "steps": 0, "target_updates": 0,
                              "train_seconds": 0.0, "runs": 1, "history": [], "evals": [], "settings": settings,
                              "cap_seconds": {str(n): 0.0 for n in SIZES}, "mastered": [], "exams": {}})
                target.load_state_dict(net.state_dict())
    else:
        target.load_state_dict(net.state_dict())
    target.eval()
    cubes = {n: Cube(n, SAME_CENTRES) for n in SIZES}
    rng = np.random.default_rng(int(time.time()))
    last_save, t_run = time.time(), time.time()
    losses, steps_at_log, since_update, t_log = [], state["steps"], 0, time.time()

    while time.time() < t_end:
        n = SIZES[state["size_index"]]
        if n not in state["mastered"] and ("exam" in state or exam_due(state, n)):
            state.setdefault("exam", new_result(n))
            if exam_chunk(state, net, cubes[n], max_minutes=min(8, (t_end - time.time()) / 60)):
                finish_exam(state, n)
            if time.time() - last_save > args.save_every * 60:
                state["train_seconds"] += time.time() - last_save; last_save = time.time()
                save(state, net, target, opt)
            t_log, steps_at_log = time.time(), state["steps"]      # exam time is not training speed
            continue
        if state["size_index"] > 0 and rng.random() < REHEARSE:
            n = SIZES[rng.integers(0, state["size_index"])]       # keep practising smaller cubes
        cube, k = cubes[n], state["kmax"][str(n)]
        B = BATCH[n]
        t_step = time.time()
        # label a quarter-batch of new cubes, add them to the pool, train on a sample of the pool
        fresh = max(1, B // REUSE)
        depth = rng.integers(0, k + 3, fresh)          # 2 beyond K: its neighbours get trained too
        fp, fr = cube.scramble(fresh, depth, rng)
        fy = training_targets(target, cube, fp, fr, net if IMPROVED else None).astype(np.float32)
        if n in pools:
            P0, R0, Y0 = pools[n]
            fp, fr, fy = np.concatenate([P0, fp])[-B * 16:], np.concatenate([R0, fr])[-B * 16:], np.concatenate([Y0, fy])[-B * 16:]
        pools[n] = (fp, fr, fy)
        pick = rng.integers(0, len(fy), B)
        pos, rot = fp[pick], fr[pick]
        y = torch.from_numpy(fy[pick])
        pred = net(torch.from_numpy(cube.features(pos, rot)), n)
        loss = torch.nn.functional.mse_loss(pred, y)
        if not torch.isfinite(loss):
            # a broken step: go back to the frozen copy and take smaller steps
            net.load_state_dict(target.state_dict())
            for g in opt.param_groups:
                g["lr"] *= 0.5
            print("non-finite loss: restored frozen copy, halved learning rate", flush=True)
            continue
        opt.zero_grad(); loss.backward()
        torch.nn.utils.clip_grad_norm_(net.parameters(), 5.0)
        opt.step()
        losses.append(loss.item()); state["steps"] += 1; since_update += 1
        if k >= DEPTH_CAP[n] and n == SIZES[state["size_index"]]:
            state["cap_seconds"][str(n)] += time.time() - t_step

        # frozen copy catches up when training has settled (or every 2,000 steps at most)
        if since_update >= 500 and (np.mean(losses[-200:]) < 0.05 or since_update >= 2000):
            target.load_state_dict(net.state_dict()); state["target_updates"] += 1; since_update = 0
            pools.clear()                                          # old answers are out of date now

        if state["steps"] % 250 == 0:
            cur = SIZES[state["size_index"]]; ccube = cubes[cur]; ck = state["kmax"][str(cur)]
            rate = greedy_rate(net, ccube, ck, rng)
            rp, rr = ccube.scramble(100, np.full(100, 100), rng)     # fully random cubes of the current size
            rand_est = float(estimate(net, ccube, rp, rr).mean())
            mins = (time.time() - t_log) / 60
            state["history"].append({"time": time.strftime("%m-%d %H:%M", time.gmtime()), "size": cur, "k": ck,
                                     "loss": float(np.mean(losses[-250:])), "greedy": rate, "rand_est": rand_est,
                                     "rate": (state["steps"] - steps_at_log) / max(mins, 1e-9)})
            state["history"] = state["history"][-300:]
            steps_at_log, t_log = state["steps"], time.time()
            print(f"step {state['steps']}: {cur}x{cur} K={ck} loss={np.mean(losses[-250:]):.3f} greedy={rate:.2f}", flush=True)
            state.setdefault("k_steps", {})
            state["k_steps"][str(cur)] = state["k_steps"].get(str(cur), 0) + 250
            # move on when walking straight to solved works 85% of the time, or after 5,000 steps
            # at this depth anyway (deep cubes need search, not a straight walk; training covers
            # every depth up to K + 2, so nothing is skipped)
            ks = state["k_steps"][str(cur)]
            if IMPROVED:
                # after 5,000 steps only if the network still tells depth K from K-2 (checked every 1,000
                # steps); otherwise keep practising this depth, up to 15,000 steps
                go = rate >= 0.85 or ks >= MAX_K_STEPS or (ks >= 5000 and ks % 1000 == 0
                                                             and depth_gap(net, ccube, ck, rng) >= MIN_DEPTH_GAP)
            else:
                go = rate >= 0.85 or ks >= 5000
            if ck < DEPTH_CAP[cur] and go:
                state["kmax"][str(cur)] = ck + 1
                state["k_steps"][str(cur)] = 0

        if time.time() - last_save > args.save_every * 60:
            state["train_seconds"] += time.time() - last_save; last_save = time.time()
            save(state, net, target, opt)

    # end of run: check that the smaller sizes are not forgotten - every benchmark cube for the 2x2 (100),
    # 30 for bigger sizes, within 6 minutes shared between them (keeps the job inside GitHub's 6-hour limit),
    # then one test on random cubes of the current size (kept last: PROGRESS.md shows the last test), then save
    cur = SIZES[state["size_index"]]
    smaller = SIZES[:state["size_index"]]
    for s in smaller:
        e = evaluate(net, cubes[s], rng, 100 if s == 2 else 30, max_minutes=6 / len(smaller))
        e["time"] = time.strftime("%m-%d %H:%M", time.gmtime()); state["evals"].append(e)
        print(f"forgetting check {s}x{s}: solved {e['solved']}/{e['count']}", flush=True)
    e = evaluate(net, cubes[cur], rng, 10 if cur > 2 else 30)
    e["time"] = time.strftime("%m-%d %H:%M", time.gmtime()); state["evals"].append(e)
    state["evals"] = state["evals"][-100:]
    state["train_seconds"] += time.time() - last_save
    save(state, net, target, opt, final=True)
    print("saved", flush=True)

if __name__ == "__main__":
    main()
