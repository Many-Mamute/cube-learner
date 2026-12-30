# Cube learner progress: variant `optimal3`

Updated 2026-12-30 20:42 UTC · run 3 · 377,720 training steps · 982 million examples · 8.9 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 12-30 17:51 | 8,192 | 40/40 | 23.02 | 0 | - | - |
| 12-30 12:17 | 8,192 | 48/48 | 23.62 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 12-30 20:37 | 3x3 | 9.305 | 509 | 9.8e-04 | 20.8 |
| 12-30 20:32 | 3x3 | 9.286 | 498 | 9.8e-04 | 20.8 |
| 12-30 20:27 | 3x3 | 9.311 | 508 | 9.8e-04 | 20.8 |
| 12-30 20:22 | 3x3 | 9.308 | 496 | 9.8e-04 | 20.8 |
| 12-30 20:17 | 3x3 | 9.295 | 509 | 9.8e-04 | 20.8 |
| 12-30 20:12 | 3x3 | 9.326 | 506 | 9.8e-04 | 20.8 |
| 12-30 20:07 | 3x3 | 9.316 | 508 | 9.8e-04 | 20.8 |
| 12-30 20:02 | 3x3 | 9.318 | 503 | 9.8e-04 | 20.8 |
| 12-30 19:57 | 3x3 | 9.335 | 505 | 9.8e-04 | 20.8 |
| 12-30 19:52 | 3x3 | 9.316 | 502 | 9.8e-04 | 20.8 |
| 12-30 19:47 | 3x3 | 9.338 | 506 | 9.8e-04 | 20.8 |
| 12-30 19:42 | 3x3 | 9.339 | 504 | 9.8e-04 | 20.8 |
| 12-30 19:37 | 3x3 | 9.323 | 507 | 9.8e-04 | 20.8 |
| 12-30 19:32 | 3x3 | 9.346 | 494 | 9.8e-04 | 20.8 |
| 12-30 19:27 | 3x3 | 9.343 | 507 | 9.8e-04 | 20.8 |
