"""Speed of one walk3 training step on this machine (random weights, nothing is saved).  python -m experiments.speed.bench"""
import os, platform, time
import torch
from cube_learner import walk3 as w

def run(width, threads, secs=25, dtype=None):
    torch.set_num_threads(threads); torch.manual_seed(0)
    net = w.Net(width); opt = torch.optim.Adam(net.parameters(), lr=1e-3); g = torch.Generator().manual_seed(1)
    n, t0, warm = 0, time.time(), True
    while True:
        x, y = w.walks(w.WALKS, g)
        for idx in torch.randperm(len(x), generator=g).split(w.BATCH):
            with torch.autocast("cpu", dtype=torch.bfloat16, enabled=dtype == "bf16"):
                p = net(x[idx])
            loss = torch.nn.functional.mse_loss(p.float(), y[idx])
            opt.zero_grad(); loss.backward()
            torch.nn.utils.clip_grad_norm_(net.parameters(), 100.0); opt.step(); loss.item(); n += 1
        if warm and time.time() - t0 > 4:
            n, t0, warm = 0, time.time(), False
        elif not warm and time.time() - t0 > secs:
            return n / (time.time() - t0) * 60

print("RESULT machine", platform.machine(), platform.platform(), "cores", os.cpu_count(), "torch", torch.__version__, flush=True)
for width in (512, 1024):
    for threads in sorted({os.cpu_count(), max(1, os.cpu_count() // 2)}):
        print(f"RESULT width {width} threads {threads}: {run(width, threads):.0f} steps/min", flush=True)
    print(f"RESULT width {width} bf16: {run(width, os.cpu_count(), 12, 'bf16'):.0f} steps/min", flush=True)
