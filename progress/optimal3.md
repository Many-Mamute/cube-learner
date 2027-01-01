# Cube learner progress: variant `optimal3`

Updated 2027-01-01 09:02 UTC · run 12 · 1,524,400 training steps · 3,963 million examples · 43.2 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 01-01 05:50 | 8,192 | 22/22 | 22.50 | 18 | 1.73 | 32% |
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
| 01-01 08:57 | 3x3 | 8.987 | 496 | 5.9e-04 | 21.0 |
| 01-01 08:52 | 3x3 | 9.006 | 491 | 5.9e-04 | 21.0 |
| 01-01 08:47 | 3x3 | 9.034 | 499 | 5.9e-04 | 21.0 |
| 01-01 08:42 | 3x3 | 9.002 | 496 | 5.9e-04 | 21.0 |
| 01-01 08:37 | 3x3 | 9.017 | 501 | 5.9e-04 | 21.0 |
| 01-01 08:32 | 3x3 | 9.002 | 489 | 5.9e-04 | 21.0 |
| 01-01 08:27 | 3x3 | 9.007 | 507 | 6.0e-04 | 21.0 |
| 01-01 08:22 | 3x3 | 9.014 | 479 | 6.0e-04 | 21.0 |
| 01-01 08:17 | 3x3 | 9.000 | 493 | 6.0e-04 | 21.0 |
| 01-01 08:12 | 3x3 | 9.017 | 477 | 6.0e-04 | 21.0 |
| 01-01 08:07 | 3x3 | 9.009 | 482 | 6.0e-04 | 21.0 |
| 01-01 08:02 | 3x3 | 9.012 | 482 | 6.0e-04 | 21.0 |
| 01-01 07:57 | 3x3 | 8.993 | 494 | 6.0e-04 | 21.0 |
| 01-01 07:52 | 3x3 | 9.018 | 492 | 6.0e-04 | 21.0 |
| 01-01 07:47 | 3x3 | 9.019 | 500 | 6.1e-04 | 21.0 |
