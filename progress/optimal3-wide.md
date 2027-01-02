# Cube learner progress: variant `optimal3-wide`

Updated 2027-01-02 15:19 UTC · run 20 · 1,143,530 training steps · 2,973 million examples · 71.6 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 01-02 12:18 | 8,192 | 10/10 | 23.10 | 9 | 2.20 | 30% |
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

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 01-02 15:14 | 3x3 | 8.731 | 492 | 1.7e-04 | 21.0 |
| 01-02 15:09 | 3x3 | 8.715 | 491 | 1.7e-04 | 21.0 |
| 01-02 15:04 | 3x3 | 8.712 | 494 | 1.7e-04 | 21.0 |
| 01-02 14:59 | 3x3 | 8.721 | 491 | 1.7e-04 | 21.0 |
| 01-02 14:54 | 3x3 | 8.726 | 494 | 1.7e-04 | 21.0 |
| 01-02 14:49 | 3x3 | 8.727 | 474 | 1.7e-04 | 21.0 |
| 01-02 14:44 | 3x3 | 8.725 | 490 | 1.7e-04 | 21.0 |
| 01-02 14:39 | 3x3 | 8.713 | 487 | 1.8e-04 | 21.0 |
| 01-02 14:34 | 3x3 | 8.727 | 495 | 1.8e-04 | 21.0 |
| 01-02 14:29 | 3x3 | 8.725 | 486 | 1.8e-04 | 21.0 |
| 01-02 14:24 | 3x3 | 8.734 | 496 | 1.8e-04 | 21.0 |
| 01-02 14:19 | 3x3 | 8.693 | 490 | 1.8e-04 | 21.0 |
| 01-02 14:14 | 3x3 | 8.729 | 495 | 1.8e-04 | 21.0 |
| 01-02 14:09 | 3x3 | 8.735 | 488 | 1.8e-04 | 20.9 |
| 01-02 14:04 | 3x3 | 8.722 | 494 | 1.8e-04 | 21.0 |
