"""
3x3-only trainer that aims for OPTIMAL solutions (Campante, 30 Dec: optimise the 3x3 before the 4x4).

  python -m cube_learner.walk3 --minutes 320                              train, as train.py does
  python -m cube_learner.walk3 --exam 0:100 --width 65536                 test the saved model, nothing is trained

WHAT IS DIFFERENT FROM train.py
  - Moves: the 12 quarter turns of the outer faces, nothing else. Centres then never move, so results compare
    directly with the optimal solver (V14) and with published work (average optimum about 20.6).
  - What the network sees: for each of the 20 corners and edges, which of its 24 (place, turn) states it is in.
    Centre twists cannot be seen on a real cube, so they are left out.
  - Training answer: how many random moves made this cube. It is often more than the true distance, but it does
    not depend on the network's own guesses, so it cannot collapse, and it needs no scoring of neighbours
    (the method of CayleyPy, arXiv 2502.13266).
  - Score: the average gap to the optimal length of the same test cubes (benchmarks/3x3-optimal.json).
"""

import argparse, json, math, os, platform, time
import numpy as np
import torch
from .engine import Cube, ROT, MUL

K = 26                                  # longest walk; no 3x3 needs more than 26 quarter turns
WALKS, BATCH = 1000, 2600               # walks made at once (each gives K examples), examples per step
LR, LR_END, LR_HOURS = 1e-3, 2e-5, 96.0  # the learning rate falls along a cosine over this many training hours
EMA = 0.9995                            # tests use a running average of the weights, which is less noisy
TEST_WIDTH, TEST_MINUTES = 8192, 12     # end-of-run test
ARM = platform.machine() == "aarch64"    # GitHub's ARM machines multiply 16-bit numbers in hardware: ~2.5x faster, same learning
                                        # (IMPROVEMENTS.md, 31 Dec). Never on their x86 machines: ~35x SLOWER there
GOAL = 0.5                              # ready for the 4x4: average gap to optimal on all 100 cubes

# ---------------------------------------------------------------- the cube: 20 numbers, one per corner or edge
_c = Cube(3)
PIECES = np.flatnonzero(_c.kind != 1)
P = len(PIECES)
MOVES = [i for i, (axis, h, q) in enumerate(_c.moves) if h != 0]
def _name(i):
    axis, h, q = _c.moves[i]
    clockwise = (i % 2 == 0) == (h > 0)                     # the engine turns clockwise seen from the + side
    return ("RUF" if h > 0 else "LDB")[axis] + ("" if clockwise else "'")
NAMES = [_name(i) for i in MOVES]
INVERSE = torch.tensor([NAMES.index(n[0] if n.endswith("'") else n + "'") for n in NAMES])
def _tables():
    """T[move, piece, state] -> new state, and hash numbers per (piece, state)."""
    T = np.zeros((12, P, 24), dtype=np.int64)
    for m, i in enumerate(MOVES):
        axis, h, q = _c.moves[i]
        for p, home in enumerate(_c.home[PIECES]):
            for r in range(24):
                T[m, p, r] = MUL[q, r] if (ROT[r] @ home)[axis] == h else r
    H = np.random.default_rng(3).integers(-2**62, 2**62, (P, 24))
    return torch.from_numpy(T), torch.from_numpy(H)
T, H = _tables()
AT = torch.arange(P)
T_FLAT = T.permute(1, 2, 0).reshape(P * 24, 12)              # (piece, state) -> its 12 next states

def apply(s, m):
    return T[m[:, None], AT, s]

def expand(s):
    """All 12 neighbours of every cube: (B, P) -> (B * 12, P)."""
    return T_FLAT[s + AT * 24].transpose(1, 2).reshape(-1, P)

def solved(s):
    return (s == 0).all(1)

def from_names(scramble):
    s = torch.zeros(1, P, dtype=torch.long)
    for name in scramble.split():
        s = apply(s, torch.tensor([NAMES.index(name)]))
    return s

def walks(n, gen=None):
    """n random walks from solved that never undo the last move: K * n cubes and how many moves made each."""
    s, last, cubes = torch.zeros(n, P, dtype=torch.long), None, []
    for _ in range(K):
        if last is None:
            m = torch.randint(0, 12, (n,), generator=gen)
        else:                                               # one of the 11 moves other than the undo
            m = torch.randint(0, 11, (n,), generator=gen); m += m >= INVERSE[last]
        s = apply(s, m); last = m; cubes.append(s)
    return torch.cat(cubes), torch.arange(1, K + 1).repeat_interleave(n).float()

# ---------------------------------------------------------------- the network
class Net(torch.nn.Module):
    def __init__(self, width=None, blocks=None):
        super().__init__()
        self.d = width or int(os.environ.get("MLP_WIDTH", 512)); self.layers = blocks or int(os.environ.get("MLP_BLOCKS", 2))
        self.inp = torch.nn.EmbeddingBag(P * 24, self.d, mode="sum")     # same as a linear layer on 480 on/off inputs, but faster
        torch.nn.init.normal_(self.inp.weight, 0, P ** -0.5)
        self.bias = torch.nn.Parameter(torch.zeros(self.d))
        self.blocks = torch.nn.ModuleList(torch.nn.Sequential(torch.nn.Linear(self.d, self.d), torch.nn.ReLU(),
                                                              torch.nn.Linear(self.d, self.d)) for _ in range(self.layers))
        self.out = torch.nn.Linear(self.d, 1)
        torch.nn.init.constant_(self.out.bias, (K + 1) / 2)

    def forward(self, s):
        h = torch.relu(self.inp(s + AT * 24) + self.bias)
        for b in self.blocks:
            h = torch.relu(h + b(h))
        return self.out(h).squeeze(1)

def config(net):
    return {"format_version": 1, "arch": "walk3", "d_model": net.d, "layers": net.layers,
            "features": "3x3 only: for each of the 20 corners and edges (engine order), which of its 24 rotations it has, one-hot; see walk3.py",
            "output": "estimated random-walk length in quarter turns of the outer faces"}

# ---------------------------------------------------------------- search
@torch.inference_mode()
def beam(net, start, width, max_depth=60, chunk=16384):
    """Keep the `width` best cubes, make all 12 moves from each, repeat. Returns (moves, cubes scored)."""
    if solved(start)[0]:
        return [], 0
    s, parents, scored = start, [], 0
    seen = H[AT, s].sum(1)
    for _ in range(max_depth):
        ch = expand(s); hit = solved(ch)
        if hit.any():
            i = int(hit.nonzero()[0]); path = [i % 12]; i //= 12
            for par in reversed(parents):
                path.append(int(par[i]) % 12); i = int(par[i]) // 12
            return path[::-1], scored
        key, order = H[AT, ch].sum(1).sort()
        new = torch.ones(len(key), dtype=torch.bool); new[1:] = key[1:] != key[:-1]
        new &= seen[torch.searchsorted(seen, key).clamp(max=len(seen) - 1)] != key
        idx = order[new]
        if not len(idx):
            return None, scored
        v = torch.cat([net(ch[idx[i:i + chunk]]) for i in range(0, len(idx), chunk)]); scored += len(idx)
        keep = idx[v.topk(width, largest=False).indices] if len(idx) > width else idx
        parents.append(keep.int()); s = ch[keep]
        seen = torch.cat([seen, H[AT, s].sum(1)]).sort().values
    return None, scored

def test_cubes():
    """The 100 cubes of benchmarks/3x3.json, written as outer turns, with their optimal length where it is known."""
    with open("benchmarks/3x3-optimal.json") as f:
        return json.load(f)

def test(net, cubes, width, max_minutes=1e9):
    t0, rows = time.time(), []
    for i in cubes:
        c = test_cubes()[i]; s = from_names(c["scramble"])
        path, scored = beam(net, s, width)
        if path is not None:                                # replay it: a solution only counts if it really solves the cube
            for m in path:
                s = apply(s, torch.tensor([m]))
            assert solved(s)[0]
        rows.append({"cube": i, "moves": None if path is None else len(path), "optimal": c["optimal"], "at_least": c["at_least"], "scored": scored,
                     "solution": None if path is None else " ".join(NAMES[m] for m in path)})
        if time.time() - t0 > max_minutes * 60:
            break
    return rows

def summary(rows, width):
    ok = [r for r in rows if r["moves"] is not None]; known = [r for r in ok if r["optimal"] is not None]
    # where the optimum is not proven yet, the proven minimum stands in for it, so the gap can only be overstated
    mean = lambda x: float(np.mean(x)) if len(x) else None
    return {"time": time.strftime("%m-%d %H:%M", time.gmtime()), "size": 3, "width": width, "solved": len(ok), "count": len(rows),
            "lengths": [r["moves"] for r in ok], "optimal": [r["optimal"] for r in known], "nodes": [r["scored"] for r in rows],
            "compared": len(known), "gap": mean([r["moves"] - r["at_least"] for r in ok]),
            "share_optimal": mean([r["moves"] == r["at_least"] for r in ok])}

# ---------------------------------------------------------------- training
def write_progress(state, variant):
    f1 = lambda x: "-" if x is None else f"{x:.2f}"
    lines = [f"# Cube learner progress: variant `{variant}`", "",
             f"Updated {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())} · run {state['runs']} · {state['steps']:,} training steps · "
             f"{state['examples'] / 1e6:,.0f} million examples · {state['train_seconds'] / 3600:.1f} h of training", "",
             "**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). "
             f"There is no depth curriculum: every batch mixes walks of 1 to {K} moves, so the depth never changes.", "",
             f"Goal before the 4x4: an average gap to optimal of {GOAL} moves or less on all 100 test cubes.", "",
             "## Tests on fully random cubes (beam search)", "",
             "| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |",
             "|---|---|---|---|---|---|---|"]
    for e in state["evals"][-15:][::-1]:
        share = "-" if e["share_optimal"] is None else f"{100 * e['share_optimal']:.0f}%"
        lines.append(f"| {e['time']} | {e['width']:,} | {e['solved']}/{e['count']} | {f1(np.mean(e['lengths']) if e['lengths'] else None)} | "
                     f"{e['compared']} | {f1(e['gap'])} | {share} |")
    lines += ["", "## Training log (latest first)", "",
              "The loss cannot reach 0: the same cube can come from walks of different lengths.", "",
              "| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |", "|---|---|---|---|---|---|"]
    for h in state["history"][-15:][::-1]:
        lines.append(f"| {h['time']} | 3x3 | {h['loss']:.3f} | {h['rate']:.0f} | {h['lr']:.1e} | {h['rand_est']:.1f} |")
    os.makedirs("progress", exist_ok=True)
    with open(f"progress/{variant}.md", "w") as f:
        f.write("\n".join(lines) + "\n")

def load(tr):
    """(state, net, average net, optimiser) from the last save, or a fresh start."""
    if os.environ.get("PUSH_PROGRESS"):
        tr.restore_models()
    net, avg = Net(), Net()
    opt = torch.optim.Adam(net.parameters(), lr=LR)
    avg.load_state_dict(net.state_dict())
    state = {"size_index": 1, "kmax": {"2": 1, "3": K, "4": 1, "5": 1}, "depth_note": f"3x3 only, walks of 1 to {K} moves", "steps": 0,
             "examples": 0, "train_seconds": 0.0, "runs": 0, "history": [], "evals": [], "exams": {}, "mastered": [], "cap_seconds": {}}
    if os.path.exists(f"{tr.CKPT}/state.json") and os.path.exists(f"{tr.CKPT}/model.pt"):
        with open(f"{tr.CKPT}/state.json") as f:
            state = json.load(f)
        ck = torch.load(f"{tr.CKPT}/model.pt")
        net.load_state_dict(ck["net"]); avg.load_state_dict(ck["avg"]); opt.load_state_dict(ck["opt"])
    return state, net, avg, opt

def save(tr, state, net, avg, opt, final=False):
    os.makedirs(tr.CKPT, exist_ok=True)
    np.savez(f"{tr.CKPT}/weights.npz", **{k: v.numpy() for k, v in avg.state_dict().items()})
    with open(f"{tr.CKPT}/model_config.json", "w") as f:
        json.dump(config(net), f, indent=1)
    torch.save({"net": net.state_dict(), "avg": avg.state_dict(), "opt": opt.state_dict()}, f"{tr.CKPT}/model.pt.tmp")
    os.replace(f"{tr.CKPT}/model.pt.tmp", f"{tr.CKPT}/model.pt")
    with open(f"{tr.CKPT}/state.json", "w") as f:
        json.dump(state, f)
    write_progress(state, tr.VARIANT); tr.write_summary()
    if os.environ.get("PUSH_PROGRESS"):
        tr.push_all(math.inf, final)                        # models once an hour, so that the repository doesn't fill up

def train(minutes, save_every):
    from . import train as tr
    cpus = os.cpu_count() or 2
    torch.set_num_threads(cpus if ARM else max(1, cpus // 2))   # x86: 4 "cores" are 2 real ones, and 2 threads are faster
    t_end = tr.end_time(minutes)
    if t_end is None:
        return
    state, net, avg, opt = load(tr)
    state["runs"] += 1
    state["settings"] = f"3x3 only, aims for optimal: walk-length answers, no centre twists, outer quarter turns, width {net.d}, blocks {net.layers}"
    gen = torch.Generator().manual_seed(int(time.time()))
    losses, t_save, t_log, steps_log = [], time.time(), time.time(), state["steps"]
    rand = torch.zeros(500, P, dtype=torch.long)
    for _ in range(100):
        rand = apply(rand, torch.randint(0, 12, (500,), generator=gen))
    while time.time() < t_end:
        hours = (state["train_seconds"] + time.time() - t_save) / 3600
        lr = LR_END + (LR - LR_END) * 0.5 * (1 + math.cos(math.pi * min(1.0, hours / LR_HOURS)))
        for g in opt.param_groups:
            g["lr"] = lr
        x, y = walks(WALKS, gen)
        for idx in torch.randperm(len(x), generator=gen).split(BATCH):
            with torch.autocast("cpu", dtype=torch.bfloat16, enabled=ARM):
                est = net(x[idx])
            loss = torch.nn.functional.mse_loss(est.float(), y[idx])
            if not torch.isfinite(loss):
                raise RuntimeError("the loss is not a number: stopping so that the last good save is kept")
            opt.zero_grad(); loss.backward()
            torch.nn.utils.clip_grad_norm_(net.parameters(), 100.0)
            opt.step(); state["steps"] += 1; state["examples"] += len(idx); losses.append(loss.item())
            with torch.no_grad():
                torch._foreach_lerp_(list(avg.parameters()), list(net.parameters()), 1 - min(EMA, state["steps"] / (state["steps"] + 10)))
        if time.time() - t_log > 300 or not state["history"] and time.time() - t_log > 20:
            with torch.inference_mode():
                est = float(avg(rand).mean())
            state["history"] = (state["history"] + [{"time": time.strftime("%m-%d %H:%M", time.gmtime()), "size": 3, "k": K, "loss": float(np.mean(losses)),
                                "lr": lr, "rate": (state["steps"] - steps_log) / ((time.time() - t_log) / 60), "rand_est": est}])[-300:]
            print(state["history"][-1], flush=True)
            losses, t_log, steps_log = [], time.time(), state["steps"]
        if time.time() - t_save > save_every * 60:
            state["train_seconds"] += time.time() - t_save; t_save = time.time()
            save(tr, state, net, avg, opt)
    state["train_seconds"] += time.time() - t_save
    save(tr, state, net, avg, opt)                          # before the test, so that a problem there loses nothing
    e = summary(test(avg, range(100), TEST_WIDTH, float(os.environ.get("TEST_MINUTES", TEST_MINUTES))), TEST_WIDTH)
    state["evals"] = (state["evals"] + [e])[-100:]
    print("test:", e, flush=True)
    save(tr, state, net, avg, opt, final=True)

def exam(cubes, width, out):
    """Test the saved model (branch models-<variant>) on some of the 100 cubes and write one line per cube."""
    from . import train as tr
    torch.set_num_threads(os.cpu_count() or 2)
    tr.restore_models()
    with open(f"{tr.CKPT}/model_config.json") as f:
        c = json.load(f)
    net = Net(c["d_model"], c["layers"])
    w = np.load(f"{tr.CKPT}/weights.npz"); net.load_state_dict({k: torch.from_numpy(w[k]) for k in w.files})
    a, b = map(int, cubes.split(":"))
    for i in range(a, b):
        r = dict(test(net, [i], width)[0], width=width)
        print(json.dumps(r), flush=True)
        if out:
            with open(out, "a") as f:
                f.write(json.dumps(r) + "\n")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=320); ap.add_argument("--save-every", type=float, default=10)
    ap.add_argument("--exam", help="first:last cube of the 100, e.g. 0:10"); ap.add_argument("--width", type=int, default=65536)
    ap.add_argument("--out")
    a = ap.parse_args()
    exam(a.exam, a.width, a.out) if a.exam else train(a.minutes, a.save_every)
