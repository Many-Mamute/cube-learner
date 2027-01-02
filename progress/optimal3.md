# Cube learner progress: variant `optimal3`

Updated 2027-01-02 04:18 UTC · run 17 · 2,846,060 training steps · 7,400 million examples · 61.4 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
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
| 12-31 00:17 | 8,192 | 30/30 | 23.33 | 0 | 2.80 | 7% |
| 12-30 23:24 | 8,192 | 25/25 | 23.36 | 0 | 2.88 | 12% |
| 12-30 17:51 | 8,192 | 40/40 | 23.02 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 01-02 04:14 | 3x3 | 8.912 | 1671 | 3.0e-04 | 21.0 |
| 01-02 04:09 | 3x3 | 8.918 | 1615 | 3.0e-04 | 21.0 |
| 01-02 04:04 | 3x3 | 8.917 | 1662 | 3.1e-04 | 21.0 |
| 01-02 03:59 | 3x3 | 8.928 | 1638 | 3.1e-04 | 21.0 |
| 01-02 03:54 | 3x3 | 8.923 | 1684 | 3.1e-04 | 21.0 |
| 01-02 03:49 | 3x3 | 8.914 | 1640 | 3.1e-04 | 21.0 |
| 01-02 03:44 | 3x3 | 8.927 | 1665 | 3.1e-04 | 21.1 |
| 01-02 03:39 | 3x3 | 8.915 | 1634 | 3.1e-04 | 21.1 |
| 01-02 03:34 | 3x3 | 8.914 | 1677 | 3.1e-04 | 21.0 |
| 01-02 03:29 | 3x3 | 8.915 | 1657 | 3.1e-04 | 21.0 |
| 01-02 03:24 | 3x3 | 8.920 | 1670 | 3.1e-04 | 21.0 |
| 01-02 03:19 | 3x3 | 8.916 | 1631 | 3.2e-04 | 21.0 |
| 01-02 03:14 | 3x3 | 8.916 | 1679 | 3.2e-04 | 21.0 |
| 01-02 03:09 | 3x3 | 8.928 | 1670 | 3.2e-04 | 21.0 |
| 01-02 03:04 | 3x3 | 8.927 | 1680 | 3.2e-04 | 21.0 |
