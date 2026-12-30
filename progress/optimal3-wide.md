# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-30 23:46 UTC · run 4 · 137,870 training steps · 358 million examples · 11.7 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 12-30 23:25 | 8,192 | 17/17 | 23.12 | 0 | 2.47 | 18% |
| 12-30 17:51 | 8,192 | 7/7 | 24.14 | 0 | - | - |
| 12-30 12:18 | 8,192 | 9/9 | 24.22 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 12-30 23:41 | 3x3 | 9.284 | 234 | 9.6e-04 | 21.1 |
| 12-30 23:36 | 3x3 | 9.334 | 266 | 9.7e-04 | 21.1 |
| 12-30 23:31 | 3x3 | 9.327 | 268 | 9.7e-04 | 21.1 |
| 12-30 23:09 | 3x3 | 9.343 | 278 | 9.7e-04 | 20.8 |
| 12-30 23:04 | 3x3 | 9.323 | 273 | 9.7e-04 | 20.8 |
| 12-30 22:59 | 3x3 | 9.371 | 279 | 9.7e-04 | 20.8 |
| 12-30 22:54 | 3x3 | 9.332 | 275 | 9.7e-04 | 20.9 |
| 12-30 22:49 | 3x3 | 9.353 | 276 | 9.7e-04 | 20.8 |
| 12-30 22:44 | 3x3 | 9.359 | 260 | 9.7e-04 | 20.8 |
| 12-30 22:39 | 3x3 | 9.366 | 277 | 9.7e-04 | 20.8 |
| 12-30 22:34 | 3x3 | 9.353 | 276 | 9.7e-04 | 20.8 |
| 12-30 22:29 | 3x3 | 9.367 | 280 | 9.7e-04 | 20.8 |
| 12-30 22:24 | 3x3 | 9.336 | 275 | 9.7e-04 | 20.8 |
| 12-30 22:19 | 3x3 | 9.360 | 278 | 9.7e-04 | 20.8 |
| 12-30 22:14 | 3x3 | 9.348 | 276 | 9.7e-04 | 20.8 |
