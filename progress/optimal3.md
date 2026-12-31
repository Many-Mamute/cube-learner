# Cube learner progress: variant `optimal3`

Updated 2026-12-31 22:12 UTC · run 9 · 1,230,410 training steps · 3,199 million examples · 33.1 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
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
| 12-31 22:08 | 3x3 | 9.059 | 756 | 7.4e-04 | 21.0 |
| 12-31 22:03 | 3x3 | 9.062 | 746 | 7.4e-04 | 21.0 |
| 12-31 21:58 | 3x3 | 9.053 | 749 | 7.4e-04 | 21.0 |
| 12-31 21:53 | 3x3 | 9.053 | 742 | 7.4e-04 | 21.0 |
| 12-31 21:48 | 3x3 | 9.056 | 761 | 7.5e-04 | 21.0 |
| 12-31 21:43 | 3x3 | 9.068 | 712 | 7.5e-04 | 21.0 |
| 12-31 21:38 | 3x3 | 9.042 | 757 | 7.5e-04 | 21.0 |
| 12-31 21:33 | 3x3 | 9.060 | 739 | 7.5e-04 | 21.0 |
| 12-31 21:28 | 3x3 | 9.055 | 757 | 7.5e-04 | 21.0 |
| 12-31 21:23 | 3x3 | 9.062 | 749 | 7.5e-04 | 21.0 |
| 12-31 21:18 | 3x3 | 9.072 | 741 | 7.5e-04 | 21.0 |
| 12-31 21:12 | 3x3 | 9.051 | 734 | 7.5e-04 | 21.0 |
| 12-31 21:07 | 3x3 | 9.061 | 743 | 7.6e-04 | 21.0 |
| 12-31 21:02 | 3x3 | 9.063 | 737 | 7.6e-04 | 21.0 |
| 12-31 20:57 | 3x3 | 9.050 | 742 | 7.6e-04 | 21.0 |
