"""
One look, 12 scores: a 3x3-only network that scores all 12 moves of a cube at once (Campante, 1 Jan).

  python -m cube_learner.moves12 --minutes 320                      train, as walk3.py does
  python -m cube_learner.moves12 --exam 0:100 --width 65536         test the saved model, nothing is trained

WHY
  walk3's network scores one cube at a time. To extend a cube, the search makes all 12 moves and looks at all 12 results.
  This network looks once, at the cube itself, and gives the 12 results' scores together. The moves are simply numbered
  0 to 11 (walk3.NAMES). Nearly all solving time is the network's maths, so fewer looks means a faster, or wider, search.

HOW IT LEARNS
  - The teacher is a walk3 network that keeps training by itself (TEACHER, normally optimal3). It is only read, never changed.
  - Random walks give cubes; the teacher looks at all 12 results of each; this network learns those 12 numbers.
  - It starts from zero. Copies of the teacher learned far slower: they know how far a cube is, not which way to turn.
  - Two parts: how the 12 moves compare (`pol`), and how far the cube is on average (`val`). Both train the body: in a test that
    compared the moves as well as training `val` apart, and made its distances much better (off by 1.07 moves, not 1.79).
  - A pool of labelled cubes is reused about twice, because labelling costs more than learning.

THE SEARCH (beam search, as in walk3)
  - The tests use both networks: this one shortlists the 1.5 x width best moves, and the teacher looks at those results only and
    makes the final choice. On the 100 test cubes that took 2.6x less time than the teacher looking at everything, for 0.2 more
    moves; in equal time it searches 3x wider and needs 0.2 fewer.
  - The cube and its inverse share one beam: solving the inverse backwards solves the cube in as many moves.
  - A table of every cube within 6 moves of solved ends the search about 6 steps early.
Looking once per cube, the shared beam and the table are from FrugalCube (arXiv 2612.07292); learning from a teacher and letting
it make the final choice are ours. Results: IMPROVEMENTS.md, 1 Jan.
"""

import argparse, io, json, math, os, subprocess, time
import numpy as np
import torch
from . import walk3 as w
from .engine import INV, MUL, ROT

P, AT = w.P, w.AT
TEACHER = os.environ.get("TEACHER") or "optimal3"
WIDE, WIDTH, BLOCKS = 1000, 512, 2       # the body: 480 on/off inputs -> WIDE -> WIDTH, then BLOCKS residual blocks
WALKS, BATCH, STEPS = 1000, 2600, 20     # walks labelled at a time, cubes per training step, steps between two labellings
POOL = 3_500_000                         # labelled cubes kept; new ones replace the oldest
NEAR = 4                                 # cubes closer to solved than this are left to the table
LR, LR_END, LR_HOURS = 1e-3, 2e-5, 96.0
TEST_WIDTH, TEST_MINUTES, TABLE = 16384, 12, 6
KEEP = 1.5                               # with a judge: how many times `width` moves this network shortlists
FAST16 = w.ARM or bool(getattr(torch.cpu, "_is_amx_tile_supported", lambda: False)())     # 16-bit maths in hardware
def sixteen(): return torch.autocast("cpu", dtype=torch.bfloat16, enabled=FAST16)

# ---------------------------------------------------------------- the network
class Net(torch.nn.Module):
    def __init__(self, wide=None, width=None, blocks=None):
        super().__init__()
        nn = torch.nn
        self.wide, self.d, self.layers = wide or WIDE, width or WIDTH, blocks or BLOCKS
        self.inp = nn.EmbeddingBag(P * 24, self.wide, mode="sum")
        nn.init.normal_(self.inp.weight, 0, P ** -0.5)
        self.n0, self.l1, self.n1 = nn.BatchNorm1d(self.wide), nn.Linear(self.wide, self.d), nn.BatchNorm1d(self.d)
        self.blocks = nn.ModuleList(nn.Sequential(nn.Linear(self.d, self.d), nn.BatchNorm1d(self.d), nn.ReLU(),
                                                  nn.Linear(self.d, self.d), nn.BatchNorm1d(self.d)) for _ in range(self.layers))
        self.pol = nn.Linear(self.d, 12)
        self.val = nn.Sequential(nn.Linear(self.d, 256), nn.ReLU(), nn.Linear(256, 1))
        nn.init.constant_(self.val[2].bias, (w.K + 1) / 2)

    def forward(self, s):
        """(B, 20) cubes -> how each move compares with the cube's average move (B, 12), and that average (B,)."""
        h = torch.relu(self.n0(self.inp(s + AT * 24)))
        h = torch.relu(self.n1(self.l1(h)))
        for b in self.blocks:
            h = torch.relu(h + b(h))
        a = self.pol(h).float()
        return a - a.mean(1, keepdim=True), self.val(h).float().squeeze(1)

    def scores(self, s):
        """(B, 20) cubes -> estimated moves left after each of the 12 moves (B, 12)."""
        a, v = self(s)
        return a + v[:, None]

def config(net):
    return {"format_version": 1, "arch": "moves12", "wide": net.wide, "d_model": net.d, "layers": net.layers, "teacher": TEACHER,
            "features": "3x3 only: for each of the 20 corners and edges (engine order), which of its 24 rotations it has, one-hot; see walk3.py",
            "output": "for each of the 12 outer quarter turns (order " + " ".join(w.NAMES) + "): estimated moves left after making it"}

# ---------------------------------------------------------------- helpers
def _dest():
    """D[p, r]: the place that piece p sits in when turned by r, as the number of the piece that belongs there."""
    home = w._c.home[w.PIECES].astype(int); at = {tuple(x): i for i, x in enumerate(home)}
    return torch.tensor([[at[tuple(ROT[r] @ home[p])] for r in range(24)] for p in range(P)])
DEST, INV_T = _dest(), torch.from_numpy(INV.astype(np.int64))

def inverse(s):
    """The cube that the scramble makes when its moves are undone from solved. s: one cube (1, P)."""
    out = torch.empty_like(s); out[0, DEST[AT, s[0]]] = INV_T[s[0]]
    return out

def keys(s): return w.H[AT, s].sum(1)
def isin(sorted_keys, k): return sorted_keys[torch.searchsorted(sorted_keys, k).clamp(max=len(sorted_keys) - 1)] == k
def first_of_each(k, known):
    """(sorted keys, positions) of the cubes that are new: not repeated in k and not in `known`."""
    k, order = k.sort(stable=True)
    new = torch.ones(len(k), dtype=torch.bool); new[1:] = k[1:] != k[:-1]
    new &= ~isin(known, k)
    return k[new], order[new]

_TABLES = {}
def near_table(depth):
    """Every cube within `depth` moves of solved: (sorted keys, moves left)."""
    if depth not in _TABLES:
        s = torch.zeros(1, P, dtype=torch.long); seen = keys(s); layers = [seen]
        for _ in range(depth):
            ch = w.expand(s); k, i = first_of_each(keys(ch), seen)
            s = ch[i]; layers.append(k); seen = torch.cat([seen, k]).sort().values
        k, order = torch.cat(layers).sort()
        _TABLES[depth] = k, torch.cat([torch.full((len(x),), d) for d, x in enumerate(layers)])[order]
    return _TABLES[depth]

def teacher_net(name):
    """The teacher's latest saved weights, from branch models-<name>."""
    get = lambda f: subprocess.run(["git", "show", f"FETCH_HEAD:checkpoint/{name}/{f}"], capture_output=True, check=True).stdout
    subprocess.run(["git", "fetch", "-q", "--depth", "1", "origin", f"models-{name}"], check=True)
    c, z = json.loads(get("model_config.json")), np.load(io.BytesIO(get("weights.npz")))
    net = w.Net(c["d_model"], c["layers"]); net.load_state_dict({k: torch.from_numpy(z[k]) for k in z.files})
    return net.eval()

@torch.inference_mode()
def look(net, s, chunk=8192):
    with sixteen():
        return torch.cat([net(s[i:i + chunk]).float() for i in range(0, len(s), chunk)])

# ---------------------------------------------------------------- search
@torch.inference_mode()
def search(net, start, width, judge=None, keep=KEEP, both=True, table=TABLE, max_depth=45):
    """Returns (moves, looks).
    net: a walk3 net (looks at every new cube) or this file's Net (one look per kept cube). With a `judge` (a walk3 net), Net only
    shortlists the keep * width best moves, and the judge looks at those results and picks the `width` cubes to go on with."""
    if w.solved(start)[0]:
        return [], 0
    one_look = isinstance(net, Net)
    short = int(keep * width) if judge else width
    s = torch.cat([start, inverse(start)]) if both else start
    seen, parents, looks = keys(s).sort().values, [], 0
    near, left = near_table(table)
    far = look(judge, s) if judge else None                  # the judge's moves-left for the cubes in s; later ones are known already
    looks += len(s) if judge else 0
    for _ in range(max_depth):
        if one_look:                                        # score the moves, then make only the best ones
            c = (look(lambda x: net(x)[0], s) + far[:, None] if judge else look(net.scores, s)).view(-1); looks += len(s)
            n = min(len(c), short + short // 2)
            while True:
                made = c.topk(n, largest=False).indices
                ch = w.T_FLAT[s[made // 12] + AT * 24, (made % 12)[:, None]]
                k, i = first_of_each(keys(ch), seen)
                if len(i) >= short or n == len(c):
                    break
                n = min(len(c), 2 * n)                      # too many repeats: make more
        else:                                               # make every move, then score the results
            made = torch.arange(len(s) * 12); ch = w.expand(s)
            k, i = first_of_each(keys(ch), seen)
        if not len(i):
            return None, looks
        j = torch.searchsorted(near, k).clamp(max=len(near) - 1); hit = (near[j] == k).nonzero()[:, 0]
        if len(hit):                                        # close enough: read the rest from the table
            i = int(i[hit[left[j[hit]].argmin()]]); cube, t, path = ch[i:i + 1], int(made[i]), []
            for par in reversed([*parents, None]):
                if par is not None:
                    t = int(par[t // 12])
                path.append(t % 12)
            path.reverse()
            while not w.solved(cube)[0]:
                nb = w.expand(cube); kn = keys(nb); q = torch.searchsorted(near, kn).clamp(max=len(near) - 1)
                m = int(torch.where(near[q] == kn, left[q], 99).argmin()); path.append(m); cube = nb[m:m + 1]
            return ([int(w.INVERSE[m]) for m in reversed(path)] if t // 12 == 1 else path), looks
        if one_look:
            sc = c[made[i]]
            if judge:
                if len(i) > short:
                    best = sc.topk(short, largest=False).indices; i, k = i[best], k[best]
                sc = look(judge, ch[i]); looks += len(i)
        else:
            sc = look(net, ch[i]); looks += len(i)
        if len(i) > width:
            best = sc.topk(width, largest=False).indices; i, k, sc = i[best], k[best], sc[best]
        far = sc
        parents.append(made[i].int()); s = ch[i]; seen = torch.cat([seen, k]).sort().values
    return None, looks

def test(net, cubes, width, max_minutes=1e9, **kw):
    t0, rows = time.time(), []
    for i in cubes:
        c = w.test_cubes()[i]; s = w.from_names(c["scramble"]); t = time.time()
        path, looks = search(net, s, width, **kw); t = time.time() - t
        if path is not None:                                # replay it: a solution only counts if it really solves the cube
            for m in path:
                s = w.apply(s, torch.tensor([m]))
            assert w.solved(s)[0]
        rows.append({"cube": i, "moves": None if path is None else len(path), "optimal": c["optimal"], "at_least": c["at_least"],
                     "scored": looks, "seconds": round(t, 2), "solution": None if path is None else " ".join(w.NAMES[m] for m in path)})
        if time.time() - t0 > max_minutes * 60:
            break
    return rows

# ---------------------------------------------------------------- training
def label(teacher, gen):
    """New cubes from random walks, and the teacher's moves-left for all 12 results of each."""
    x, y = w.walks(WALKS, gen); x = x[y >= NEAR]
    return x, look(teacher, w.expand(x)).view(-1, 12)

def agreement(net, x, v):
    """(how well the 12 scores follow the teacher's, 0 to 1; how many moves worse its favourite move is, by the teacher's scores)"""
    net.eval(); a = torch.cat([a for a, _ in (_eval(net, x[i:i + 8192]) for i in range(0, len(x), 8192))]); net.train()
    d = v - v.mean(1, keepdim=True)
    return float((a * d).sum() / (a.norm() * d.norm())), float((v.gather(1, a.argmin(1)[:, None])[:, 0] - v.amin(1)).mean())

@torch.inference_mode()
def _eval(net, x):
    with sixteen():
        return net(x)

def write_progress(state, variant):
    f = lambda x, n=2: "-" if x is None else f"{x:.{n}f}"
    lines = [f"# Cube learner progress: variant `{variant}`", "",
             f"Updated {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())} · run {state['runs']} · {state['steps']:,} training steps · "
             f"{state['train_seconds'] / 3600:.1f} h of training", "",
             f"**3x3 only: one look scores all 12 moves.** It learns from `{TEACHER}`, which keeps training separately. "
             "Moves are quarter turns of the outer faces (a half turn counts as 2).", "",
             f"Goal before the 4x4: an average gap to optimal of {w.GOAL} moves or less on all 100 test cubes.", "",
             f"## Tests on fully random cubes (beam search; `{TEACHER}` makes the final choice)", "",
             "| When (UTC) | Best cubes kept | Solved | Avg moves | Seconds per cube | Avg gap to optimal (at most) | Solved optimally (at least) |",
             "|---|---|---|---|---|---|---|"]
    for e in state["evals"][-15:][::-1]:
        share = "-" if e["share_optimal"] is None else f"{100 * e['share_optimal']:.0f}%"
        lines.append(f"| {e['time']} | {e['width']:,} | {e['solved']}/{e['count']} | {f(np.mean(e['lengths']) if e['lengths'] else None)} | "
                     f"{f(e['seconds'], 1)} | {f(e['gap'])} | {share} |")
    lines += ["", "## Training log (latest first)", "",
              f"Agreement: how closely the 12 scores follow `{TEACHER}`'s (1 = exactly). Cost: how many moves worse its favourite move is, by `{TEACHER}`'s scores.", "",
              "| When (UTC) | Size | Loss | Agreement | Cost | Steps/min | Learning rate |", "|---|---|---|---|---|---|---|"]
    for h in state["history"][-15:][::-1]:
        lines.append(f"| {h['time']} | 3x3 | {h['loss']:.3f} | {h['agreement']:.3f} | {h['cost']:.2f} | {h['rate']:.0f} | {h['lr']:.1e} |")
    os.makedirs("progress", exist_ok=True)
    with open(f"progress/{variant}.md", "w") as out:
        out.write("\n".join(lines) + "\n")

def load(tr):
    if os.environ.get("PUSH_PROGRESS"):
        tr.restore_models()
    net = Net(); opt = torch.optim.Adam(net.parameters(), lr=LR)
    state = {"size_index": 1, "kmax": {"2": 1, "3": w.K, "4": 1, "5": 1}, "depth_note": f"3x3 only, walks of {NEAR} to {w.K} moves", "steps": 0,
             "train_seconds": 0.0, "runs": 0, "history": [], "evals": [], "exams": {}, "mastered": [], "cap_seconds": {}}
    if os.path.exists(f"{tr.CKPT}/state.json") and os.path.exists(f"{tr.CKPT}/model.pt"):
        with open(f"{tr.CKPT}/state.json") as f:
            state = json.load(f)
        ck = torch.load(f"{tr.CKPT}/model.pt"); net.load_state_dict(ck["net"]); opt.load_state_dict(ck["opt"])
    return state, net, opt

def save(tr, state, net, opt, final=False):
    os.makedirs(tr.CKPT, exist_ok=True)
    np.savez(f"{tr.CKPT}/weights.npz", **{k: v.numpy() for k, v in net.state_dict().items()})
    with open(f"{tr.CKPT}/model_config.json", "w") as f:
        json.dump(config(net), f, indent=1)
    torch.save({"net": net.state_dict(), "opt": opt.state_dict()}, f"{tr.CKPT}/model.pt.tmp")
    os.replace(f"{tr.CKPT}/model.pt.tmp", f"{tr.CKPT}/model.pt")
    with open(f"{tr.CKPT}/state.json", "w") as f:
        json.dump(state, f)
    write_progress(state, tr.VARIANT); tr.write_summary()
    if os.environ.get("PUSH_PROGRESS"):
        tr.push_all(math.inf, final)                        # models once an hour, so that the repository doesn't fill up

def train(minutes, save_every):
    from . import train as tr
    cpus = os.cpu_count() or 2
    torch.set_num_threads(cpus if FAST16 else max(1, cpus // 2))
    t_end = tr.end_time(minutes)
    if t_end is None:
        return
    state, net, opt = load(tr)
    teacher = teacher_net(TEACHER)                          # its newest version, at the start of every run
    state["runs"] += 1
    state["settings"] = f"3x3 only, one look scores all 12 moves, learns from {TEACHER}, body {net.wide}-{net.d}, blocks {net.layers}"
    gen = torch.Generator().manual_seed(int(time.time()))
    exam_x, exam_v = label(teacher, torch.Generator().manual_seed(5))
    S, V, filled, at = torch.empty(POOL, P, dtype=torch.int8), torch.empty(POOL, 12, dtype=torch.float16), 0, 0
    losses, t_save, t_log, steps_log = [], time.time(), time.time(), state["steps"]
    while time.time() < t_end:
        x, v = label(teacher, gen); n = min(len(x), POOL - at)
        S[at:at + n], V[at:at + n] = x[:n].to(torch.int8), v[:n].half()
        at = (at + n) % POOL; filled = max(filled, at if at else POOL)
        hours = (state["train_seconds"] + time.time() - t_save) / 3600
        lr = LR_END + (LR - LR_END) * 0.5 * (1 + math.cos(math.pi * min(1.0, hours / LR_HOURS)))
        for g in opt.param_groups:
            g["lr"] = lr
        for _ in range(STEPS):
            i = torch.randint(0, filled, (BATCH,), generator=gen); v = V[i].float(); mean = v.mean(1)
            with sixteen():
                a, m = net(S[i].long())
            loss = ((a - (v - mean[:, None])) ** 2).mean()
            total = loss + 0.05 * ((m - mean) ** 2).mean()
            if not torch.isfinite(total):
                raise RuntimeError("the loss is not a number: stopping so that the last good save is kept")
            opt.zero_grad(); total.backward()
            torch.nn.utils.clip_grad_norm_(net.parameters(), 10.0)
            opt.step(); state["steps"] += 1; losses.append(loss.item())
        if time.time() - t_log > 300 or not state["history"] and time.time() - t_log > 20:
            good, cost = agreement(net, exam_x, exam_v)
            state["history"] = (state["history"] + [{"time": time.strftime("%m-%d %H:%M", time.gmtime()), "size": 3, "k": w.K, "loss": float(np.mean(losses)),
                                "agreement": good, "cost": cost, "lr": lr, "rate": (state["steps"] - steps_log) / ((time.time() - t_log) / 60)}])[-300:]
            print(state["history"][-1], flush=True)
            losses, t_log, steps_log = [], time.time(), state["steps"]
        if time.time() - t_save > save_every * 60:
            state["train_seconds"] += time.time() - t_save; t_save = time.time()
            save(tr, state, net, opt)
    state["train_seconds"] += time.time() - t_save
    save(tr, state, net, opt)                               # before the test, so that a problem there loses nothing
    rows = test(net.eval(), range(100), TEST_WIDTH, float(os.environ.get("TEST_MINUTES", TEST_MINUTES)), judge=teacher)
    e = dict(w.summary(rows, TEST_WIDTH), seconds=float(np.mean([r["seconds"] for r in rows])))
    state["evals"] = (state["evals"] + [e])[-100:]
    print("test:", e, flush=True)
    save(tr, state, net, opt, final=True)

def exam(cubes, width, out):
    """Test the saved model (branch models-<variant>) on some of the 100 cubes and write one line per cube."""
    from . import train as tr
    torch.set_num_threads(os.cpu_count() or 2)
    tr.restore_models()
    with open(f"{tr.CKPT}/model_config.json") as f:
        c = json.load(f)
    if c["arch"] == "walk3":                                # the older networks can use this search too, without a judge
        net, judge = w.Net(c["d_model"], c["layers"]), None
    else:
        net, judge = Net(c["wide"], c["d_model"], c["layers"]), teacher_net(c["teacher"])
    z = np.load(f"{tr.CKPT}/weights.npz"); net.load_state_dict({k: torch.from_numpy(z[k]) for k in z.files}); net.eval()
    a, b = map(int, cubes.split(":"))
    for i in range(a, b):
        r = dict(test(net, [i], width, judge=judge)[0], width=width)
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
