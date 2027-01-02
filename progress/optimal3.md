# Cube learner progress: variant `optimal3`

Updated 2027-01-02 12:49 UTC · run 20 · 3,584,550 training steps · 9,320 million examples · 69.3 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 01-02 12:18 | 8,192 | 41/41 | 22.80 | 39 | 2.10 | 22% |
| 01-02 11:24 | 8,192 | 40/40 | 22.82 | 38 | 2.15 | 20% |
| 01-02 05:50 | 8,192 | 42/42 | 22.81 | 39 | 2.10 | 21% |
| 01-02 00:17 | 8,192 | 41/41 | 22.66 | 37 | 1.95 | 24% |
| 01-01 23:23 | 8,192 | 41/41 | 22.90 | 37 | 2.20 | 17% |
| 01-01 17:51 | 8,192 | 27/27 | 22.81 | 22 | 2.07 | 22% |
| 01-01 12:18 | 8,192 | 36/36 | 22.89 | 29 | 2.22 | 17% |
| 01-01 11:23 | 8,192 | 24/24 | 22.75 | 20 | 2.00 | 21% |
| 01-01 05:50 | 8,192 | 22/22 | 22.50 | 18 | 1.73 | 32% |
| 01-01 00:17 | 8,192 | 24/24 | 22.50 | 20 | 1.75 | 29% |
| 12-31 23:24 | 8,192 | 38/38 | 22.97 | 31 | 2.32 | 16% |
| 12-31 17:51 | 8,192 | 25/25 | 22.80 | 21 | 2.08 | 24% |
| 12-31 12:17 | 8,192 | 47/47 | 23.11 | 37 | 2.43 | 11% |
| 12-31 11:23 | 8,192 | 34/34 | 23.00 | 27 | 2.29 | 15% |
| 12-31 05:50 | 8,192 | 25/25 | 23.28 | 21 | 2.56 | 20% |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 01-02 12:49 | 3x3 | 8.899 | 1542 | 2.0e-04 | 21.1 |
| 01-02 12:44 | 3x3 | 8.879 | 1496 | 2.0e-04 | 21.1 |
| 01-02 12:39 | 3x3 | 8.892 | 1541 | 2.0e-04 | 21.1 |
| 01-02 12:34 | 3x3 | 8.890 | 1366 | 2.0e-04 | 21.1 |
| 01-02 12:29 | 3x3 | 8.883 | 1580 | 2.0e-04 | 21.0 |
| 01-02 12:24 | 3x3 | 8.886 | 1550 | 2.0e-04 | 21.1 |
| 01-02 12:05 | 3x3 | 8.892 | 1528 | 2.0e-04 | 21.0 |
| 01-02 12:00 | 3x3 | 8.903 | 1569 | 2.0e-04 | 21.0 |
| 01-02 11:55 | 3x3 | 8.892 | 1529 | 2.0e-04 | 21.0 |
| 01-02 11:50 | 3x3 | 8.892 | 1527 | 2.1e-04 | 21.0 |
| 01-02 11:45 | 3x3 | 8.889 | 1461 | 2.1e-04 | 21.0 |
| 01-02 11:40 | 3x3 | 8.891 | 1536 | 2.1e-04 | 21.0 |
| 01-02 11:35 | 3x3 | 8.893 | 1370 | 2.1e-04 | 21.0 |
| 01-02 11:29 | 3x3 | 8.889 | 1564 | 2.1e-04 | 21.0 |
| 01-02 11:07 | 3x3 | 8.897 | 1566 | 2.1e-04 | 21.1 |
