# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-31 19:33 UTC · run 9 · 306,630 training steps · 797 million examples · 30.3 h of training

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
| 12-31 19:28 | 3x3 | 9.047 | 219 | 7.8e-04 | 21.0 |
| 12-31 19:23 | 3x3 | 9.053 | 221 | 7.8e-04 | 21.0 |
| 12-31 19:18 | 3x3 | 9.070 | 219 | 7.8e-04 | 21.0 |
| 12-31 19:13 | 3x3 | 9.066 | 204 | 7.8e-04 | 21.0 |
| 12-31 19:08 | 3x3 | 9.030 | 217 | 7.8e-04 | 21.0 |
| 12-31 19:03 | 3x3 | 9.080 | 212 | 7.8e-04 | 21.0 |
| 12-31 18:58 | 3x3 | 9.070 | 211 | 7.9e-04 | 21.0 |
| 12-31 18:53 | 3x3 | 9.072 | 212 | 7.9e-04 | 21.0 |
| 12-31 18:48 | 3x3 | 9.048 | 223 | 7.9e-04 | 21.0 |
| 12-31 18:43 | 3x3 | 9.079 | 213 | 7.9e-04 | 20.9 |
| 12-31 18:38 | 3x3 | 9.083 | 218 | 7.9e-04 | 20.9 |
| 12-31 18:33 | 3x3 | 9.061 | 219 | 7.9e-04 | 20.9 |
| 12-31 18:28 | 3x3 | 9.074 | 229 | 7.9e-04 | 20.9 |
| 12-31 18:23 | 3x3 | 9.067 | 224 | 7.9e-04 | 20.9 |
| 12-31 18:18 | 3x3 | 9.067 | 221 | 7.9e-04 | 20.9 |
