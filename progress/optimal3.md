# Cube learner progress: variant `optimal3`

Updated 2027-01-02 09:11 UTC · run 18 · 3,290,120 training steps · 8,554 million examples · 66.1 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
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
| 12-31 00:17 | 8,192 | 30/30 | 23.33 | 0 | 2.80 | 7% |
| 12-30 23:24 | 8,192 | 25/25 | 23.36 | 0 | 2.88 | 12% |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 01-02 09:07 | 3x3 | 8.896 | 1581 | 2.4e-04 | 21.1 |
| 01-02 09:02 | 3x3 | 8.897 | 1555 | 2.4e-04 | 21.1 |
| 01-02 08:57 | 3x3 | 8.886 | 1567 | 2.4e-04 | 21.1 |
| 01-02 08:52 | 3x3 | 8.893 | 1563 | 2.4e-04 | 21.1 |
| 01-02 08:47 | 3x3 | 8.898 | 1568 | 2.4e-04 | 21.1 |
| 01-02 08:42 | 3x3 | 8.898 | 1549 | 2.4e-04 | 21.1 |
| 01-02 08:37 | 3x3 | 8.903 | 1571 | 2.4e-04 | 21.0 |
| 01-02 08:32 | 3x3 | 8.908 | 1533 | 2.5e-04 | 21.0 |
| 01-02 08:27 | 3x3 | 8.910 | 1574 | 2.5e-04 | 21.1 |
| 01-02 08:22 | 3x3 | 8.904 | 1533 | 2.5e-04 | 21.1 |
| 01-02 08:17 | 3x3 | 8.912 | 1577 | 2.5e-04 | 21.1 |
| 01-02 08:12 | 3x3 | 8.909 | 1552 | 2.5e-04 | 21.1 |
| 01-02 08:07 | 3x3 | 8.898 | 1573 | 2.5e-04 | 21.0 |
| 01-02 08:02 | 3x3 | 8.897 | 1560 | 2.5e-04 | 21.0 |
| 01-02 07:57 | 3x3 | 8.909 | 1571 | 2.5e-04 | 21.0 |
