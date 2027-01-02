# Cube learner progress: variant `optimal3-wide`

Updated 2027-01-02 01:40 UTC · run 17 · 760,080 training steps · 1,976 million examples · 58.6 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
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
| 12-30 23:25 | 8,192 | 17/17 | 23.12 | 0 | 2.47 | 18% |
| 12-30 17:51 | 8,192 | 7/7 | 24.14 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 01-02 01:36 | 3x3 | 8.794 | 477 | 3.4e-04 | 21.0 |
| 01-02 01:31 | 3x3 | 8.811 | 455 | 3.5e-04 | 21.0 |
| 01-02 01:26 | 3x3 | 8.815 | 475 | 3.5e-04 | 21.0 |
| 01-02 01:21 | 3x3 | 8.808 | 481 | 3.5e-04 | 21.0 |
| 01-02 01:16 | 3x3 | 8.819 | 480 | 3.5e-04 | 21.0 |
| 01-02 01:11 | 3x3 | 8.801 | 473 | 3.5e-04 | 21.0 |
| 01-02 01:06 | 3x3 | 8.806 | 482 | 3.5e-04 | 21.0 |
| 01-02 01:01 | 3x3 | 8.801 | 471 | 3.5e-04 | 21.0 |
| 01-02 00:56 | 3x3 | 8.786 | 473 | 3.5e-04 | 21.0 |
| 01-02 00:51 | 3x3 | 8.805 | 478 | 3.6e-04 | 21.0 |
| 01-02 00:46 | 3x3 | 8.807 | 475 | 3.6e-04 | 21.0 |
| 01-02 00:41 | 3x3 | 8.823 | 471 | 3.6e-04 | 21.1 |
| 01-02 00:36 | 3x3 | 8.810 | 475 | 3.6e-04 | 21.1 |
| 01-02 00:31 | 3x3 | 8.844 | 413 | 3.6e-04 | 21.1 |
| 01-02 00:25 | 3x3 | 8.803 | 480 | 3.6e-04 | 21.1 |
