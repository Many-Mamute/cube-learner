"""
Checkpoint search: search a few moves ahead, commit to the best cube found, repeat.

From the current cube, a beam search looks up to L moves ahead (keeping the `width` cubes the
network likes best at each step). The cube with the lowest estimate seen anywhere in that
segment becomes the checkpoint: the moves to it are kept and the search starts again from it,
forgetting everything else. Committing is a bet that the checkpoint really is closer to solved.

  L = 1                 -> always take the move the network likes best (greedy)
  L = very large        -> never commit: the ordinary beam search (search.beam_solve)

How far to look ahead before each commitment (L) comes from a rule (see RULES):
  fixed:      the same L every time
  estimate:   longer when the network says the cube is far away, shorter when it says close
  margin:     longer when the network can hardly tell the possible next moves apart
              (best and second-best next cube scored almost the same), i.e. when it is lost;
              this needs no new training: the uncertainty is read off the estimates it gives anyway

Used only by benchmarks (cube_learner/subgoal_bench.py); training does not use it.
"""

import numpy as np
from .search import estimate


def segment_len_fixed(L):
    return lambda h, margin: L


def segment_len_estimate(near, far, threshold):
    """near/far: look-ahead when the estimate is below/above threshold."""
    return lambda h, margin: near if h < threshold else far


def segment_len_margin(sure, unsure, min_margin):
    """unsure look-ahead when best and second-best next cubes are scored within min_margin."""
    return lambda h, margin: sure if margin >= min_margin else unsure


def checkpoint_solve(net, cube, pos, rot, seg_len, width=1000, budget=600_000, max_moves=120, log=None):
    """pos, rot: one cube. seg_len(h, margin) -> look-ahead for the next segment.
    Returns (moves, cubes scored) or (None, cubes scored). log, if a list, gets one
    (estimate, margin, look-ahead, moves committed) tuple per segment."""
    if cube.is_solved(pos, rot)[0]:
        return [], 0
    path, scored = [], 0
    committed = set(cube.key(pos, rot))          # never commit to the same cube twice (no loops)
    h_now = float(estimate(net, cube, pos, rot)[0])
    while len(path) < max_moves and scored < budget:
        # first step of the segment: all neighbours, which also gives the margin
        P, R = cube.neighbours(pos, rot)
        solved = cube.is_solved(P, R)
        if solved.any():
            return path + [int(np.flatnonzero(solved)[0])], scored
        h1 = estimate(net, cube, P, R); scored += len(h1)
        two = np.sort(h1)[:2]
        margin = float(two[1] - two[0])
        L = max(1, int(seg_len(h_now, margin)))
        # beam through the segment, remembering the best cube seen (lowest estimate)
        keys = cube.key(P, R)
        seen, fresh = set(committed), {}
        for i, k in enumerate(keys):
            if k not in seen and k not in fresh:
                fresh[k] = i
        if not fresh:
            return None, scored
        idx = np.fromiter(fresh.values(), dtype=np.int64)
        h = h1[idx]
        order = np.argsort(h, kind="stable")[:width]
        keep = idx[order]
        seen.update(keys[i] for i in keep)
        paths = [[int(i)] for i in keep]
        best = (float(h[order[0]]), paths[0], P[keep[0]:keep[0] + 1], R[keep[0]:keep[0] + 1])
        pos_b, rot_b = P[keep], R[keep]
        for _ in range(L - 1):
            if scored >= budget:
                break
            P, R = cube.neighbours(pos_b, rot_b)
            solved = cube.is_solved(P, R)
            if solved.any():
                i = int(np.flatnonzero(solved)[0])
                return path + paths[i // cube.M] + [i % cube.M], scored
            keys, fresh = cube.key(P, R), {}
            for i, k in enumerate(keys):
                if k not in seen and k not in fresh:
                    fresh[k] = i
            if not fresh:
                break
            idx = np.fromiter(fresh.values(), dtype=np.int64)
            h = estimate(net, cube, P[idx], R[idx]); scored += len(idx)
            order = np.argsort(h, kind="stable")[:width]
            keep = idx[order]
            seen.update(keys[i] for i in keep)
            paths = [paths[i // cube.M] + [i % cube.M] for i in keep]
            if h[order[0]] < best[0]:
                best = (float(h[order[0]]), paths[0], P[keep[0]:keep[0] + 1], R[keep[0]:keep[0] + 1])
            pos_b, rot_b = P[keep], R[keep]
        # commit
        h_now, moves, pos, rot = best
        path += moves
        committed.update(cube.key(pos, rot))
        if log is not None:
            log.append((round(float(h1.min()), 2), round(margin, 3), L, len(moves)))
    return None, scored
