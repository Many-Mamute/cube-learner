# Checkpoint search vs. beam search (27 Dec 2026)

Question: is it better to search a few moves ahead, commit to the best cube found and start again from it
(a "checkpoint" every L moves; L = 3 was the first idea, as the integer closest to e), than to never commit?
Code: `cube_learner/subgoal.py`; benchmark: `cube_learner/subgoal_bench.py`; run with the `subgoal-bench` workflow
(run 52125671624). Network: reuse8 (models-reuse8 at d81a0d1), the best 3x3 network. Cubes: the first 10 of
`benchmarks/3x3.json` (fully random). Same network, beam width 1000, at most 600,000 cubes scored and 120 moves per
solve for checkpoint search. Per-cube lines: `*.log`.

| Method | Solved | Avg moves (solved) | Avg cubes scored | Failures ran out of |
|---|---|---|---|---|
| beam (never commit; what the exams use) | **10/10** | 34.5 | 473,266 | - |
| commit every move (greedy) | 0/10 | - | 2,160 | moves (wandering) |
| every 2 moves | 0/10 | - | 18,565 | moves |
| every 3 moves | 1/10 | 38.0 | 164,110 | moves |
| every 4 moves | 0/10 | - | 607,033 | budget |
| every 6 moves | 2/10 | 46.0 | 557,108 | budget |
| every 10 moves | 3/10 | 37.3 | 546,817 | budget |
| by estimate: 8 ahead if estimate >= 9, else 2 | 0/10 | - | 98,375 | moves |
| by uncertainty: 8 ahead if best two next moves score within 0.3, else 2 | 3/10 | 43.0 | 542,269 | budget |

## What it shows
- Every way of committing is worse than never committing. Short segments fail without using their budget: after a
  few commitments the search sits in a false bottom (the network thinks the cube is ~6 moves from solved when it is
  not) and circles there until the move limit. More budget would not help them.
- Longer segments do better because they commit less, i.e. they get closer to the plain beam search.
- The estimate rule fails because the estimate drops below 9 after the first few commitments, even on cubes that are
  still far from solved: the estimate is not reliable enough to say when the cube is close.
- The uncertainty rule (no extra training) beats every short fixed spacing and ties the best fixed one, so the
  network's uncertainty carries some signal, but not enough to make committing pay off.
- With only 10 cubes and one network the exact counts are rough; the gap between 10/10 and at most 3/10 is not.

## When checkpoints could pay off
Only with checkpoints the network is reliable about: a separate subgoal proposer trained on solved paths, or a value
network whose estimates keep separating far cubes. Re-run this benchmark when the 3x3 estimate for random cubes rises
toward their real distance (~20; now ~13), or on a future proposer.
