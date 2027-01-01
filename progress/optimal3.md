# Cube learner progress: variant `optimal3`

Updated 2027-01-01 19:21 UTC · run 15 · 1,951,010 training steps · 5,073 million examples · 52.9 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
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
| 12-30 12:17 | 8,192 | 48/48 | 23.62 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 01-01 19:17 | 3x3 | 8.970 | 1881 | 4.3e-04 | 21.0 |
| 01-01 19:12 | 3x3 | 8.962 | 1830 | 4.3e-04 | 21.0 |
| 01-01 19:07 | 3x3 | 8.975 | 1875 | 4.4e-04 | 21.0 |
| 01-01 19:02 | 3x3 | 8.963 | 1862 | 4.4e-04 | 21.0 |
| 01-01 18:57 | 3x3 | 8.975 | 1875 | 4.4e-04 | 21.0 |
| 01-01 18:52 | 3x3 | 8.970 | 1861 | 4.4e-04 | 21.0 |
| 01-01 18:47 | 3x3 | 8.962 | 1880 | 4.4e-04 | 21.1 |
| 01-01 18:42 | 3x3 | 8.978 | 1862 | 4.4e-04 | 21.0 |
| 01-01 18:37 | 3x3 | 8.977 | 1881 | 4.4e-04 | 21.0 |
| 01-01 18:32 | 3x3 | 8.981 | 1865 | 4.4e-04 | 21.0 |
| 01-01 18:27 | 3x3 | 8.968 | 1879 | 4.5e-04 | 21.0 |
| 01-01 18:22 | 3x3 | 8.969 | 1845 | 4.5e-04 | 21.0 |
| 01-01 18:17 | 3x3 | 8.979 | 1878 | 4.5e-04 | 21.0 |
| 01-01 18:12 | 3x3 | 8.975 | 1803 | 4.5e-04 | 21.0 |
| 01-01 18:07 | 3x3 | 8.974 | 1879 | 4.5e-04 | 21.0 |
