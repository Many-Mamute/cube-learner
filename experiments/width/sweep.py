"""Width against solution length and solving time, for the two-network search.
   python experiments/width/sweep.py <judge> <width> <first> <last>
Fixed copies of the networks (nets/, 1 Jan 2027), so every width uses the same weights. Only the search is timed."""
import json, os, platform, sys
sys.path.insert(0, os.getcwd())
import numpy as np, torch
from cube_learner import moves12 as m, walk3 as w

NETS = "experiments/width/nets/"
def load(name):
    c, z = json.load(open(NETS + name + ".json")), np.load(NETS + name + ".npz")
    net = m.Net(c["wide"], c["d_model"], c["layers"]) if c["arch"] == "moves12" else w.Net(c["d_model"], c["layers"])
    net.load_state_dict({k: torch.from_numpy(z[k]) for k in z.files})
    return net.eval()

judge_name, width, first, last = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
torch.set_num_threads(os.cpu_count())
net, judge = load("moves12"), load(judge_name)
m.near_table(m.TABLE)                                     # setup, not timed
m.search(net, w.from_names(w.test_cubes()[99]["scramble"]), 512, judge=judge)
out = f"experiments/width/results/{judge_name}_{width}_{first}-{last}.jsonl"
os.makedirs(os.path.dirname(out), exist_ok=True)
for i in range(first, last):
    r = dict(m.test(net, [i], width, judge=judge)[0], width=width, judge=judge_name, machine=platform.machine())
    open(out, "a").write(json.dumps(r) + "\n")
    print(i, r["moves"], r["seconds"], flush=True)
