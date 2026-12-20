"""
Solving with the network: batched weighted A*.

Keep a list of cubes still to explore, ranked by  f = 0.6 * (moves made) + (network's
estimate of moves left). Each round, take the best `batch` cubes, make every move from
each, and score all the new cubes in ONE network call (much faster than one at a time).
Cubes already seen with a shorter path are skipped. The weight 0.6 on moves made
trades a little solution length for a lot of speed (the setting DeepCubeA used).
"""

import heapq, itertools
import numpy as np
import torch

def estimate(net, cube, pos, rot, chunk=4096):
    out = []
    with torch.inference_mode():          # faster than no_grad: skips autograd bookkeeping
        for i in range(0, len(pos), chunk):
            x = torch.from_numpy(cube.features(pos[i:i + chunk], rot[i:i + chunk]))
            out.append(net(x, cube.n).numpy())
    v = np.concatenate(out) if out else np.zeros(0)
    v[cube.is_solved(pos, rot)] = 0.0
    return v

def solve(net, cube, pos, rot, max_nodes=200_000, batch=256, weight=0.6):
    """pos, rot: one cube (shape (1, P, ...)). Returns (moves, nodes expanded) or (None, nodes)."""
    start = cube.key(pos, rot)[0]
    if cube.is_solved(pos, rot)[0]:
        return [], 0
    info = {start: (None, None, 0)}                      # key -> (parent key, move, g)
    store = {start: (pos[0], rot[0])}
    tie = itertools.count()
    h0 = estimate(net, cube, pos, rot)[0]
    heap = [(h0, next(tie), start)]
    expanded = 0
    while heap and expanded < max_nodes:
        take = [heapq.heappop(heap)[2] for _ in range(min(batch, len(heap)))]
        P = np.stack([store[k][0] for k in take]); R = np.stack([store[k][1] for k in take])
        NP, NR = cube.neighbours(P, R)
        expanded += len(take)
        keys = cube.key(NP, NR)
        solved = cube.is_solved(NP, NR)
        new_idx = []
        for i, k in enumerate(keys):
            parent = take[i // cube.M]
            g = info[parent][2] + 1
            if k in info and info[k][2] <= g:
                continue
            info[k] = (parent, i % cube.M, g)
            if solved[i]:
                path = []
                while info[k][0] is not None:
                    path.append(info[k][1]); k = info[k][0]
                return path[::-1], expanded
            store[k] = (NP[i], NR[i])
            new_idx.append(i)
        if new_idx:
            h = estimate(net, cube, NP[new_idx], NR[new_idx])
            for j, i in enumerate(new_idx):
                k = keys[i]
                heapq.heappush(heap, (weight * info[k][2] + h[j], next(tie), k))
    return None, expanded

def beam_solve(net, cube, pos, rot, width=1000, max_depth=80):
    """Beam search: keep only the `width` cubes the network thinks are closest to solved,
    make every move from all of them, score the new cubes in one call, repeat. Tested on
    main's 3x3 network (20 Dec): 4/4 benchmark cubes solved in ~1-2 min each, where A*
    with 30,000 positions solved 0 - A* spends its budget re-exploring near the start.
    Returns (moves, cubes scored) or (None, cubes scored)."""
    if cube.is_solved(pos, rot)[0]:
        return [], 0
    paths, seen, scored = [[]], set(cube.key(pos, rot)), 0
    for _ in range(max_depth):
        P, R = cube.neighbours(pos, rot)
        solved = cube.is_solved(P, R)
        if solved.any():
            i = int(np.flatnonzero(solved)[0])
            return paths[i // cube.M] + [i % cube.M], scored
        keys, fresh = cube.key(P, R), {}
        for i, k in enumerate(keys):
            if k not in seen and k not in fresh:
                fresh[k] = i
        if not fresh:
            return None, scored
        idx = np.fromiter(fresh.values(), dtype=np.int64)
        h = estimate(net, cube, P[idx], R[idx]); scored += len(idx)
        keep = idx[np.argsort(h, kind="stable")[:width]]
        seen.update(keys[i] for i in keep)
        paths = [paths[i // cube.M] + [i % cube.M] for i in keep]
        pos, rot = P[keep], R[keep]
    return None, scored

def optimal_length_2x2(cube, pos, rot, limit=14):
    """Exact answer for a 2x2 by bidirectional BFS (the V1 idea), used as the score."""
    a = {cube.key(pos, rot)[0]: 0}
    sp, sr = cube.solved(1)
    b = {cube.key(sp, sr)[0]: 0}
    if set(a) & set(b):
        return 0
    fa, fb = (pos, rot), (sp, sr)
    da = db = 0
    while da + db < limit:
        grow_a = len(a) <= len(b)
        mine, other = (a, b) if grow_a else (b, a)
        NP, NR = cube.neighbours(*(fa if grow_a else fb))
        d = (da if grow_a else db) + 1
        keep, best = [], None
        for i, k in enumerate(cube.key(NP, NR)):
            if k in mine:
                continue
            mine[k] = d; keep.append(i)
            if k in other and (best is None or d + other[k] < best):
                best = d + other[k]
        if best is not None:
            return best                                 # finish the layer, then take the best meeting
        if grow_a:
            da, fa = d, (NP[keep], NR[keep])
        else:
            db, fb = d, (NP[keep], NR[keep])
    return None
