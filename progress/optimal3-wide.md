# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-30 19:43 UTC · run 3 · 75,240 training steps · 196 million examples · 7.9 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 12-30 17:51 | 8,192 | 7/7 | 24.14 | 0 | - | - |
| 12-30 12:18 | 8,192 | 9/9 | 24.22 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 12-30 19:38 | 3x3 | 9.510 | 273 | 9.8e-04 | 20.8 |
| 12-30 19:33 | 3x3 | 9.510 | 266 | 9.8e-04 | 20.8 |
| 12-30 19:28 | 3x3 | 9.506 | 276 | 9.8e-04 | 20.8 |
| 12-30 19:23 | 3x3 | 9.494 | 278 | 9.9e-04 | 20.8 |
| 12-30 19:18 | 3x3 | 9.534 | 281 | 9.9e-04 | 20.8 |
| 12-30 19:13 | 3x3 | 9.535 | 266 | 9.9e-04 | 20.8 |
| 12-30 19:08 | 3x3 | 9.528 | 286 | 9.9e-04 | 20.8 |
| 12-30 19:03 | 3x3 | 9.529 | 282 | 9.9e-04 | 20.8 |
| 12-30 18:58 | 3x3 | 9.576 | 282 | 9.9e-04 | 20.8 |
| 12-30 18:53 | 3x3 | 9.583 | 283 | 9.9e-04 | 20.8 |
| 12-30 18:48 | 3x3 | 9.598 | 279 | 9.9e-04 | 20.8 |
| 12-30 18:43 | 3x3 | 9.582 | 281 | 9.9e-04 | 20.8 |
| 12-30 18:38 | 3x3 | 9.601 | 284 | 9.9e-04 | 20.8 |
| 12-30 18:33 | 3x3 | 9.631 | 281 | 9.9e-04 | 20.8 |
| 12-30 18:28 | 3x3 | 9.623 | 285 | 9.9e-04 | 20.8 |
