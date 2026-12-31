# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-31 20:53 UTC · run 9 · 323,760 training steps · 842 million examples · 31.7 h of training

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
| 12-31 20:48 | 3x3 | 9.027 | 215 | 7.6e-04 | 21.0 |
| 12-31 20:43 | 3x3 | 9.064 | 204 | 7.6e-04 | 21.0 |
| 12-31 20:38 | 3x3 | 9.041 | 210 | 7.6e-04 | 21.0 |
| 12-31 20:33 | 3x3 | 9.057 | 208 | 7.6e-04 | 21.0 |
| 12-31 20:28 | 3x3 | 9.049 | 211 | 7.7e-04 | 21.0 |
| 12-31 20:23 | 3x3 | 9.051 | 196 | 7.7e-04 | 21.0 |
| 12-31 20:18 | 3x3 | 9.062 | 213 | 7.7e-04 | 21.0 |
| 12-31 20:13 | 3x3 | 9.021 | 218 | 7.7e-04 | 21.0 |
| 12-31 20:08 | 3x3 | 9.042 | 220 | 7.7e-04 | 21.0 |
| 12-31 20:03 | 3x3 | 9.050 | 219 | 7.7e-04 | 21.0 |
| 12-31 19:58 | 3x3 | 9.027 | 223 | 7.7e-04 | 21.0 |
| 12-31 19:53 | 3x3 | 9.049 | 215 | 7.7e-04 | 21.0 |
| 12-31 19:48 | 3x3 | 9.048 | 223 | 7.7e-04 | 21.0 |
| 12-31 19:43 | 3x3 | 9.019 | 214 | 7.8e-04 | 21.0 |
| 12-31 19:38 | 3x3 | 9.053 | 219 | 7.8e-04 | 21.0 |
