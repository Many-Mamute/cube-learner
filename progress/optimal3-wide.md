# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-31 22:33 UTC · run 9 · 346,180 training steps · 900 million examples · 33.4 h of training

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
| 12-31 22:29 | 3x3 | 8.995 | 208 | 7.4e-04 | 21.0 |
| 12-31 22:24 | 3x3 | 9.037 | 213 | 7.4e-04 | 21.0 |
| 12-31 22:19 | 3x3 | 9.001 | 233 | 7.4e-04 | 21.0 |
| 12-31 22:14 | 3x3 | 9.016 | 219 | 7.4e-04 | 21.0 |
| 12-31 22:09 | 3x3 | 8.994 | 213 | 7.4e-04 | 21.0 |
| 12-31 22:04 | 3x3 | 9.022 | 220 | 7.4e-04 | 21.0 |
| 12-31 21:59 | 3x3 | 9.031 | 228 | 7.4e-04 | 21.0 |
| 12-31 21:54 | 3x3 | 9.007 | 223 | 7.5e-04 | 21.0 |
| 12-31 21:49 | 3x3 | 9.019 | 227 | 7.5e-04 | 21.0 |
| 12-31 21:44 | 3x3 | 9.040 | 226 | 7.5e-04 | 21.0 |
| 12-31 21:39 | 3x3 | 9.026 | 230 | 7.5e-04 | 21.0 |
| 12-31 21:34 | 3x3 | 9.013 | 212 | 7.5e-04 | 21.0 |
| 12-31 21:29 | 3x3 | 9.039 | 230 | 7.5e-04 | 21.0 |
| 12-31 21:24 | 3x3 | 9.053 | 228 | 7.5e-04 | 21.0 |
| 12-31 21:19 | 3x3 | 9.042 | 233 | 7.5e-04 | 21.0 |
