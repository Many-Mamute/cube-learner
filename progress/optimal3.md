# Cube learner progress: variant `optimal3`

Updated 2027-01-01 14:29 UTC · run 14 · 1,683,670 training steps · 4,378 million examples · 48.2 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 01-01 12:18 | 8,192 | 36/36 | 22.89 | 29 | 2.22 | 17% |
| 01-01 11:23 | 8,192 | 24/24 | 22.75 | 20 | 2.00 | 21% |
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
| 01-01 14:24 | 3x3 | 8.982 | 534 | 5.1e-04 | 21.0 |
| 01-01 14:19 | 3x3 | 8.989 | 540 | 5.1e-04 | 21.0 |
| 01-01 14:14 | 3x3 | 8.982 | 532 | 5.1e-04 | 21.0 |
| 01-01 14:09 | 3x3 | 8.973 | 526 | 5.1e-04 | 21.0 |
| 01-01 14:04 | 3x3 | 8.980 | 520 | 5.1e-04 | 21.0 |
| 01-01 13:59 | 3x3 | 8.995 | 532 | 5.1e-04 | 21.0 |
| 01-01 13:54 | 3x3 | 8.986 | 521 | 5.2e-04 | 21.0 |
| 01-01 13:49 | 3x3 | 8.988 | 496 | 5.2e-04 | 21.0 |
| 01-01 13:44 | 3x3 | 8.993 | 507 | 5.2e-04 | 21.0 |
| 01-01 13:39 | 3x3 | 8.981 | 510 | 5.2e-04 | 21.0 |
| 01-01 13:34 | 3x3 | 8.985 | 537 | 5.2e-04 | 21.0 |
| 01-01 13:29 | 3x3 | 8.989 | 519 | 5.2e-04 | 21.0 |
| 01-01 13:24 | 3x3 | 8.972 | 510 | 5.2e-04 | 21.0 |
| 01-01 13:19 | 3x3 | 8.988 | 526 | 5.2e-04 | 21.0 |
| 01-01 13:14 | 3x3 | 8.987 | 525 | 5.3e-04 | 21.0 |
