# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-30 22:03 UTC · run 3 · 113,560 training steps · 295 million examples · 10.2 h of training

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
| 12-30 21:59 | 3x3 | 9.373 | 278 | 9.7e-04 | 20.8 |
| 12-30 21:54 | 3x3 | 9.398 | 269 | 9.7e-04 | 20.8 |
| 12-30 21:49 | 3x3 | 9.393 | 277 | 9.7e-04 | 20.8 |
| 12-30 21:44 | 3x3 | 9.366 | 273 | 9.7e-04 | 20.9 |
| 12-30 21:39 | 3x3 | 9.392 | 274 | 9.7e-04 | 20.9 |
| 12-30 21:34 | 3x3 | 9.396 | 255 | 9.8e-04 | 20.9 |
| 12-30 21:29 | 3x3 | 9.394 | 279 | 9.8e-04 | 20.8 |
| 12-30 21:24 | 3x3 | 9.380 | 279 | 9.8e-04 | 20.9 |
| 12-30 21:19 | 3x3 | 9.400 | 276 | 9.8e-04 | 20.9 |
| 12-30 21:14 | 3x3 | 9.405 | 277 | 9.8e-04 | 20.9 |
| 12-30 21:09 | 3x3 | 9.422 | 280 | 9.8e-04 | 20.8 |
| 12-30 21:04 | 3x3 | 9.416 | 272 | 9.8e-04 | 20.9 |
| 12-30 20:59 | 3x3 | 9.413 | 279 | 9.8e-04 | 20.9 |
| 12-30 20:54 | 3x3 | 9.459 | 279 | 9.8e-04 | 20.8 |
| 12-30 20:49 | 3x3 | 9.450 | 280 | 9.8e-04 | 20.8 |
