# Cube learner progress: variant `optimal3`

Updated 2026-12-31 18:42 UTC · run 9 · 1,074,050 training steps · 2,793 million examples · 29.6 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 12-31 17:51 | 8,192 | 25/25 | 22.80 | 21 | 2.08 | 24% |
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
| 12-31 18:37 | 3x3 | 9.074 | 742 | 7.9e-04 | 21.0 |
| 12-31 18:32 | 3x3 | 9.073 | 745 | 7.9e-04 | 21.0 |
| 12-31 18:27 | 3x3 | 9.074 | 748 | 7.9e-04 | 21.0 |
| 12-31 18:22 | 3x3 | 9.068 | 737 | 7.9e-04 | 21.0 |
| 12-31 18:17 | 3x3 | 9.073 | 739 | 7.9e-04 | 21.0 |
| 12-31 18:12 | 3x3 | 9.079 | 709 | 7.9e-04 | 21.0 |
| 12-31 18:07 | 3x3 | 9.085 | 744 | 8.0e-04 | 21.0 |
| 12-31 18:02 | 3x3 | 9.074 | 685 | 8.0e-04 | 21.0 |
| 12-31 17:57 | 3x3 | 9.078 | 758 | 8.0e-04 | 21.0 |
| 12-31 17:35 | 3x3 | 9.088 | 505 | 8.0e-04 | 20.9 |
| 12-31 17:30 | 3x3 | 9.081 | 501 | 8.0e-04 | 20.9 |
| 12-31 17:25 | 3x3 | 9.101 | 504 | 8.0e-04 | 20.9 |
| 12-31 17:20 | 3x3 | 9.096 | 498 | 8.0e-04 | 20.9 |
| 12-31 17:15 | 3x3 | 9.089 | 503 | 8.0e-04 | 20.9 |
| 12-31 17:10 | 3x3 | 9.088 | 473 | 8.1e-04 | 20.9 |
