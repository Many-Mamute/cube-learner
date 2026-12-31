# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-31 12:58 UTC · run 8 · 252,770 training steps · 657 million examples · 24.0 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 12-31 12:17 | 8,192 | 8/8 | 23.62 | 5 | 2.75 | 12% |
| 12-31 11:25 | 8,192 | 10/10 | 23.30 | 7 | 2.40 | 20% |
| 12-31 05:51 | 8,192 | 10/10 | 23.30 | 7 | 2.40 | 20% |
| 12-31 00:18 | 8,192 | 17/17 | 22.76 | 0 | 2.12 | 24% |
| 12-30 23:25 | 8,192 | 17/17 | 23.12 | 0 | 2.47 | 18% |
| 12-30 17:51 | 8,192 | 7/7 | 24.14 | 0 | - | - |
| 12-30 12:18 | 8,192 | 9/9 | 24.22 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 12-31 12:54 | 3x3 | 9.106 | 116 | 8.6e-04 | 21.0 |
| 12-31 12:49 | 3x3 | 9.150 | 116 | 8.6e-04 | 21.0 |
| 12-31 12:43 | 3x3 | 9.139 | 114 | 8.6e-04 | 21.0 |
| 12-31 12:38 | 3x3 | 9.119 | 116 | 8.6e-04 | 21.0 |
| 12-31 12:33 | 3x3 | 9.127 | 100 | 8.6e-04 | 21.0 |
| 12-31 12:28 | 3x3 | 9.108 | 114 | 8.6e-04 | 21.0 |
| 12-31 12:23 | 3x3 | 9.118 | 114 | 8.6e-04 | 21.0 |
| 12-31 12:02 | 3x3 | 9.102 | 130 | 8.6e-04 | 20.9 |
| 12-31 11:57 | 3x3 | 9.119 | 130 | 8.7e-04 | 20.9 |
| 12-31 11:52 | 3x3 | 9.115 | 131 | 8.7e-04 | 20.9 |
| 12-31 11:47 | 3x3 | 9.128 | 126 | 8.7e-04 | 20.9 |
| 12-31 11:42 | 3x3 | 9.107 | 129 | 8.7e-04 | 20.9 |
| 12-31 11:37 | 3x3 | 9.121 | 117 | 8.7e-04 | 20.9 |
| 12-31 11:31 | 3x3 | 9.096 | 131 | 8.7e-04 | 20.9 |
| 12-31 11:09 | 3x3 | 9.117 | 156 | 8.7e-04 | 21.0 |
