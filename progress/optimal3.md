# Cube learner progress: variant `optimal3`

Updated 2026-12-31 14:19 UTC · run 8 · 937,350 training steps · 2,437 million examples · 25.4 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 12-31 12:17 | 8,192 | 47/47 | 23.11 | 37 | 2.43 | 11% |
| 12-31 11:23 | 8,192 | 34/34 | 23.00 | 27 | 2.29 | 15% |
| 12-31 05:50 | 8,192 | 25/25 | 23.28 | 21 | 2.56 | 20% |
| 12-31 00:17 | 8,192 | 30/30 | 23.33 | 0 | 2.80 | 7% |
| 12-30 23:24 | 8,192 | 25/25 | 23.36 | 0 | 2.88 | 12% |
| 12-30 17:51 | 8,192 | 40/40 | 23.02 | 0 | - | - |
| 12-30 12:17 | 8,192 | 48/48 | 23.62 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 12-31 14:14 | 3x3 | 9.099 | 505 | 8.4e-04 | 20.9 |
| 12-31 14:09 | 3x3 | 9.106 | 502 | 8.4e-04 | 20.9 |
| 12-31 14:04 | 3x3 | 9.111 | 505 | 8.4e-04 | 20.9 |
| 12-31 13:59 | 3x3 | 9.119 | 499 | 8.4e-04 | 20.9 |
| 12-31 13:54 | 3x3 | 9.083 | 501 | 8.5e-04 | 20.9 |
| 12-31 13:49 | 3x3 | 9.122 | 491 | 8.5e-04 | 20.9 |
| 12-31 13:44 | 3x3 | 9.111 | 506 | 8.5e-04 | 20.9 |
| 12-31 13:39 | 3x3 | 9.101 | 489 | 8.5e-04 | 20.9 |
| 12-31 13:34 | 3x3 | 9.105 | 506 | 8.5e-04 | 20.9 |
| 12-31 13:29 | 3x3 | 9.099 | 498 | 8.5e-04 | 20.9 |
| 12-31 13:24 | 3x3 | 9.094 | 508 | 8.5e-04 | 20.9 |
| 12-31 13:19 | 3x3 | 9.119 | 500 | 8.5e-04 | 20.9 |
| 12-31 13:14 | 3x3 | 9.122 | 504 | 8.5e-04 | 20.9 |
| 12-31 13:09 | 3x3 | 9.113 | 497 | 8.5e-04 | 20.9 |
| 12-31 13:04 | 3x3 | 9.122 | 503 | 8.5e-04 | 20.9 |
