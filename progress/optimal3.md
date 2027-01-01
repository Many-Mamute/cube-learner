# Cube learner progress: variant `optimal3`

Updated 2027-01-01 00:17 UTC · run 10 · 1,296,240 training steps · 3,370 million examples · 34.7 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 01-01 00:17 | 8,192 | 24/24 | 22.50 | 20 | 1.75 | 29% |
| 12-31 23:24 | 8,192 | 38/38 | 22.97 | 31 | 2.32 | 16% |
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
| 01-01 00:00 | 3x3 | 9.024 | 597 | 7.2e-04 | 20.9 |
| 12-31 23:55 | 3x3 | 9.039 | 617 | 7.2e-04 | 20.9 |
| 12-31 23:50 | 3x3 | 9.034 | 594 | 7.2e-04 | 20.9 |
| 12-31 23:45 | 3x3 | 9.040 | 604 | 7.2e-04 | 20.9 |
| 12-31 23:40 | 3x3 | 9.046 | 543 | 7.2e-04 | 20.9 |
| 12-31 23:35 | 3x3 | 9.040 | 420 | 7.2e-04 | 20.9 |
| 12-31 23:30 | 3x3 | 9.045 | 383 | 7.2e-04 | 20.9 |
| 12-31 23:08 | 3x3 | 9.033 | 751 | 7.3e-04 | 21.0 |
| 12-31 23:03 | 3x3 | 9.037 | 745 | 7.3e-04 | 21.0 |
| 12-31 22:58 | 3x3 | 9.053 | 759 | 7.3e-04 | 21.0 |
| 12-31 22:53 | 3x3 | 9.060 | 725 | 7.3e-04 | 21.0 |
| 12-31 22:48 | 3x3 | 9.040 | 753 | 7.3e-04 | 21.0 |
| 12-31 22:43 | 3x3 | 9.062 | 741 | 7.3e-04 | 21.0 |
| 12-31 22:38 | 3x3 | 9.038 | 759 | 7.3e-04 | 21.0 |
| 12-31 22:33 | 3x3 | 9.062 | 751 | 7.4e-04 | 21.0 |
