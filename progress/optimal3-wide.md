# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-31 14:59 UTC · run 8 · 266,350 training steps · 693 million examples · 26.0 h of training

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
| 12-31 14:55 | 3x3 | 9.151 | 127 | 8.3e-04 | 21.0 |
| 12-31 14:50 | 3x3 | 9.101 | 116 | 8.3e-04 | 21.0 |
| 12-31 14:45 | 3x3 | 9.090 | 110 | 8.4e-04 | 21.0 |
| 12-31 14:40 | 3x3 | 9.080 | 107 | 8.4e-04 | 21.0 |
| 12-31 14:35 | 3x3 | 9.171 | 112 | 8.4e-04 | 21.0 |
| 12-31 14:29 | 3x3 | 9.084 | 110 | 8.4e-04 | 21.0 |
| 12-31 14:24 | 3x3 | 9.106 | 112 | 8.4e-04 | 21.0 |
| 12-31 14:19 | 3x3 | 9.090 | 111 | 8.4e-04 | 21.0 |
| 12-31 14:14 | 3x3 | 9.100 | 111 | 8.4e-04 | 21.0 |
| 12-31 14:09 | 3x3 | 9.139 | 109 | 8.4e-04 | 21.0 |
| 12-31 14:04 | 3x3 | 9.101 | 113 | 8.4e-04 | 21.0 |
| 12-31 13:59 | 3x3 | 9.105 | 113 | 8.4e-04 | 21.0 |
| 12-31 13:54 | 3x3 | 9.113 | 113 | 8.5e-04 | 21.0 |
| 12-31 13:49 | 3x3 | 9.094 | 113 | 8.5e-04 | 21.0 |
| 12-31 13:44 | 3x3 | 9.119 | 114 | 8.5e-04 | 21.0 |
