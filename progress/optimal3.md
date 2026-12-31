# Cube learner progress: variant `optimal3`

Updated 2026-12-31 09:21 UTC · run 6 · 768,870 training steps · 1,999 million examples · 20.9 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 12-31 05:50 | 8,192 | 25/25 | 23.28 | 21 | 2.56 | 20% |
| 12-31 00:17 | 8,192 | 30/30 | 23.33 | 0 | 2.80 | 7% |
| 12-30 23:24 | 8,192 | 25/25 | 23.36 | 0 | 2.88 | 12% |
| 12-30 17:51 | 8,192 | 40/40 | 23.02 | 0 | - | - |
| 12-30 12:17 | 8,192 | 48/48 | 23.62 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 12-31 09:17 | 3x3 | 9.150 | 650 | 8.9e-04 | 21.0 |
| 12-31 09:12 | 3x3 | 9.137 | 639 | 8.9e-04 | 21.0 |
| 12-31 09:07 | 3x3 | 9.152 | 640 | 8.9e-04 | 21.0 |
| 12-31 09:02 | 3x3 | 9.145 | 631 | 8.9e-04 | 21.0 |
| 12-31 08:57 | 3x3 | 9.152 | 640 | 8.9e-04 | 21.0 |
| 12-31 08:52 | 3x3 | 9.158 | 637 | 8.9e-04 | 21.0 |
| 12-31 08:47 | 3x3 | 9.148 | 646 | 9.0e-04 | 21.0 |
| 12-31 08:42 | 3x3 | 9.169 | 633 | 9.0e-04 | 21.0 |
| 12-31 08:37 | 3x3 | 9.157 | 646 | 9.0e-04 | 21.0 |
| 12-31 08:32 | 3x3 | 9.157 | 631 | 9.0e-04 | 21.0 |
| 12-31 08:27 | 3x3 | 9.152 | 635 | 9.0e-04 | 21.0 |
| 12-31 08:22 | 3x3 | 9.150 | 626 | 9.0e-04 | 21.0 |
| 12-31 08:17 | 3x3 | 9.147 | 645 | 9.0e-04 | 21.0 |
| 12-31 08:12 | 3x3 | 9.162 | 638 | 9.0e-04 | 21.0 |
| 12-31 08:07 | 3x3 | 9.167 | 642 | 9.0e-04 | 21.0 |
