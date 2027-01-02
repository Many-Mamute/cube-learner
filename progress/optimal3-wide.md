# Cube learner progress: variant `optimal3-wide`

Updated 2027-01-02 12:05 UTC · run 19 · 1,055,610 training steps · 2,745 million examples · 68.6 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 01-02 11:25 | 8,192 | 10/10 | 22.90 | 9 | 2.00 | 30% |
| 01-02 05:53 | 8,192 | 10/10 | 23.30 | 9 | 2.40 | 30% |
| 01-02 00:19 | 8,192 | 11/11 | 22.91 | 9 | 2.00 | 36% |
| 01-01 23:26 | 8,192 | 11/11 | 22.55 | 9 | 1.64 | 45% |
| 01-01 17:51 | 8,192 | 13/13 | 22.54 | 10 | 1.69 | 46% |
| 01-01 12:18 | 8,192 | 9/9 | 23.11 | 6 | 2.22 | 33% |
| 01-01 11:25 | 8,192 | 12/12 | 22.75 | 9 | 1.83 | 42% |
| 01-01 05:51 | 8,192 | 10/10 | 22.90 | 7 | 2.00 | 40% |
| 01-01 00:18 | 8,192 | 10/10 | 22.90 | 7 | 2.00 | 40% |
| 12-31 23:25 | 8,192 | 14/14 | 22.86 | 11 | 2.00 | 36% |
| 12-31 17:51 | 8,192 | 8/8 | 23.12 | 5 | 2.25 | 25% |
| 12-31 12:17 | 8,192 | 8/8 | 23.62 | 5 | 2.75 | 12% |
| 12-31 11:25 | 8,192 | 10/10 | 23.30 | 7 | 2.40 | 20% |
| 12-31 05:51 | 8,192 | 10/10 | 23.30 | 7 | 2.40 | 20% |
| 12-31 00:18 | 8,192 | 17/17 | 22.76 | 0 | 2.12 | 24% |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 01-02 12:02 | 3x3 | 8.730 | 484 | 2.1e-04 | 21.2 |
| 01-02 11:57 | 3x3 | 8.731 | 491 | 2.1e-04 | 21.2 |
| 01-02 11:52 | 3x3 | 8.725 | 487 | 2.1e-04 | 21.2 |
| 01-02 11:47 | 3x3 | 8.733 | 495 | 2.1e-04 | 21.2 |
| 01-02 11:41 | 3x3 | 8.729 | 419 | 2.1e-04 | 21.2 |
| 01-02 11:36 | 3x3 | 8.731 | 501 | 2.1e-04 | 21.2 |
| 01-02 11:31 | 3x3 | 8.736 | 500 | 2.1e-04 | 21.2 |
| 01-02 11:10 | 3x3 | 8.747 | 506 | 2.1e-04 | 21.2 |
| 01-02 11:05 | 3x3 | 8.728 | 495 | 2.1e-04 | 21.2 |
| 01-02 11:00 | 3x3 | 8.748 | 506 | 2.2e-04 | 21.2 |
| 01-02 10:55 | 3x3 | 8.703 | 504 | 2.2e-04 | 21.2 |
| 01-02 10:50 | 3x3 | 8.756 | 505 | 2.2e-04 | 21.2 |
| 01-02 10:45 | 3x3 | 8.749 | 492 | 2.2e-04 | 21.2 |
| 01-02 10:40 | 3x3 | 8.725 | 507 | 2.2e-04 | 21.2 |
| 01-02 10:35 | 3x3 | 8.740 | 499 | 2.2e-04 | 21.2 |
