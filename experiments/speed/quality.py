"""Does 16-bit (bfloat16) matrix maths learn as well as 32-bit?  python -m experiments.speed.quality fp32|bf16 fresh|resume STEPS
Same cubes, same order, same start for both; scored in 32-bit on 312,000 separate examples. Saves nothing."""
import io, subprocess, sys, time
import torch
from cube_learner import walk3 as w

mode, start, steps = sys.argv[1], sys.argv[2], int(sys.argv[3])
torch.set_num_threads(4); torch.manual_seed(0)
net, avg = w.Net(512), w.Net(512); opt = torch.optim.Adam(net.parameters(), lr=1e-3); avg.load_state_dict(net.state_dict())
if start == "resume":                      # a copy of optimal3 as it was on 31 Dec
    ref = "096d46f8590391f02e33cd9beef1e691d908f372"
    subprocess.run(["git", "fetch", "-q", "--depth", "1", "origin", ref], check=True)
    ck = torch.load(io.BytesIO(subprocess.run(["git", "show", f"{ref}:checkpoint/optimal3/model.pt"], capture_output=True, check=True).stdout))
    net.load_state_dict(ck["net"]); avg.load_state_dict(ck["avg"]); opt.load_state_dict(ck["opt"])
for q in opt.param_groups:
    q["lr"] = 8.4e-4
tg = torch.Generator().manual_seed(99); X, Y = map(torch.cat, zip(*[w.walks(1000, tg) for _ in range(12)]))

@torch.inference_mode()
def score(n):
    return sum(float(((n(a) - b) ** 2).sum()) for a, b in zip(X.split(8192), Y.split(8192))) / len(X)

g = torch.Generator().manual_seed(5); n = 0; busy = 0.0
print(f"RESULT {start} {mode} step 0: live {score(net):.4f} average {score(avg):.4f}", flush=True)
while n < steps:
    t = time.time(); x, y = w.walks(1000, g)
    for idx in torch.randperm(len(x), generator=g).split(2600):
        with torch.autocast("cpu", dtype=torch.bfloat16, enabled=mode == "bf16"):
            p = net(x[idx])
        loss = torch.nn.functional.mse_loss(p.float(), y[idx]); opt.zero_grad(); loss.backward()
        torch.nn.utils.clip_grad_norm_(net.parameters(), 100.0); opt.step(); loss.item(); n += 1
        with torch.no_grad():
            torch._foreach_lerp_(list(avg.parameters()), list(net.parameters()), 1 - (0.9995 if start == "resume" else min(0.9995, n / (n + 10))))
    busy += time.time() - t
    if n % (steps // 4) == 0:
        print(f"RESULT {start} {mode} step {n}: live {score(net):.4f} average {score(avg):.4f} ({n / busy * 60:.0f} steps/min)", flush=True)
