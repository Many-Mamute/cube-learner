# Cube learner progress: variant `optimal3-wide`

Updated 2027-01-02 04:20 UTC · run 17 · 837,300 training steps · 2,177 million examples · 61.3 h of training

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
| 01-02 04:16 | 3x3 | 8.790 | 490 | 3.0e-04 | 21.0 |
| 01-02 04:11 | 3x3 | 8.760 | 481 | 3.1e-04 | 21.0 |
| 01-02 04:06 | 3x3 | 8.768 | 482 | 3.1e-04 | 21.0 |
| 01-02 04:01 | 3x3 | 8.788 | 464 | 3.1e-04 | 21.0 |
| 01-02 03:56 | 3x3 | 8.791 | 482 | 3.1e-04 | 21.0 |
| 01-02 03:51 | 3x3 | 8.792 | 478 | 3.1e-04 | 21.0 |
| 01-02 03:46 | 3x3 | 8.783 | 490 | 3.1e-04 | 21.0 |
| 01-02 03:41 | 3x3 | 8.794 | 474 | 3.1e-04 | 21.0 |
| 01-02 03:36 | 3x3 | 8.793 | 487 | 3.1e-04 | 21.0 |
| 01-02 03:31 | 3x3 | 8.777 | 483 | 3.2e-04 | 21.0 |
| 01-02 03:26 | 3x3 | 8.797 | 482 | 3.2e-04 | 21.0 |
| 01-02 03:21 | 3x3 | 8.793 | 486 | 3.2e-04 | 21.1 |
| 01-02 03:16 | 3x3 | 8.783 | 477 | 3.2e-04 | 21.1 |
| 01-02 03:11 | 3x3 | 8.780 | 472 | 3.2e-04 | 21.1 |
| 01-02 03:06 | 3x3 | 8.796 | 488 | 3.2e-04 | 21.1 |
