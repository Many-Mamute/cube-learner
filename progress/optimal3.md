# Cube learner progress: variant `optimal3`

Updated 2026-12-31 10:21 UTC · run 6 · 807,260 training steps · 2,099 million examples · 21.9 h of training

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
| 12-31 10:17 | 3x3 | 9.134 | 647 | 8.8e-04 | 21.0 |
| 12-31 10:12 | 3x3 | 9.134 | 638 | 8.8e-04 | 21.0 |
| 12-31 10:07 | 3x3 | 9.160 | 642 | 8.8e-04 | 21.0 |
| 12-31 10:02 | 3x3 | 9.117 | 639 | 8.8e-04 | 21.0 |
| 12-31 09:57 | 3x3 | 9.123 | 643 | 8.8e-04 | 21.0 |
| 12-31 09:52 | 3x3 | 9.140 | 629 | 8.8e-04 | 21.0 |
| 12-31 09:47 | 3x3 | 9.130 | 648 | 8.9e-04 | 21.0 |
| 12-31 09:42 | 3x3 | 9.138 | 638 | 8.9e-04 | 21.0 |
| 12-31 09:37 | 3x3 | 9.164 | 644 | 8.9e-04 | 21.0 |
| 12-31 09:32 | 3x3 | 9.144 | 620 | 8.9e-04 | 21.0 |
| 12-31 09:27 | 3x3 | 9.157 | 647 | 8.9e-04 | 21.0 |
| 12-31 09:22 | 3x3 | 9.125 | 639 | 8.9e-04 | 21.0 |
| 12-31 09:17 | 3x3 | 9.150 | 650 | 8.9e-04 | 21.0 |
| 12-31 09:12 | 3x3 | 9.137 | 639 | 8.9e-04 | 21.0 |
| 12-31 09:07 | 3x3 | 9.152 | 640 | 8.9e-04 | 21.0 |
