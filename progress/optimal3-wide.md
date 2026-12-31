# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-31 18:32 UTC · run 9 · 293,680 training steps · 764 million examples · 29.3 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 12-31 17:51 | 8,192 | 8/8 | 23.12 | 5 | 2.25 | 25% |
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
| 12-31 18:28 | 3x3 | 9.074 | 229 | 7.9e-04 | 20.9 |
| 12-31 18:23 | 3x3 | 9.067 | 224 | 7.9e-04 | 20.9 |
| 12-31 18:18 | 3x3 | 9.067 | 221 | 7.9e-04 | 20.9 |
| 12-31 18:13 | 3x3 | 9.065 | 205 | 8.0e-04 | 20.9 |
| 12-31 18:07 | 3x3 | 9.075 | 184 | 8.0e-04 | 20.9 |
| 12-31 18:02 | 3x3 | 9.085 | 217 | 8.0e-04 | 20.9 |
| 12-31 17:57 | 3x3 | 9.079 | 211 | 8.0e-04 | 20.9 |
| 12-31 17:36 | 3x3 | 9.069 | 118 | 8.0e-04 | 21.0 |
| 12-31 17:31 | 3x3 | 9.131 | 118 | 8.0e-04 | 21.0 |
| 12-31 17:26 | 3x3 | 9.082 | 114 | 8.0e-04 | 21.0 |
| 12-31 17:21 | 3x3 | 9.057 | 122 | 8.0e-04 | 21.0 |
| 12-31 17:16 | 3x3 | 9.101 | 119 | 8.0e-04 | 21.0 |
| 12-31 17:11 | 3x3 | 9.061 | 116 | 8.1e-04 | 21.0 |
| 12-31 17:06 | 3x3 | 9.048 | 116 | 8.1e-04 | 21.0 |
| 12-31 17:01 | 3x3 | 9.035 | 111 | 8.1e-04 | 21.0 |
