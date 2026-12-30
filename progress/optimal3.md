# Cube learner progress: variant `optimal3`

Updated 2026-12-30 20:12 UTC · run 3 · 362,590 training steps · 943 million examples · 8.4 h of training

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
| 12-30 20:07 | 3x3 | 9.316 | 508 | 9.8e-04 | 20.8 |
| 12-30 20:02 | 3x3 | 9.318 | 503 | 9.8e-04 | 20.8 |
| 12-30 19:57 | 3x3 | 9.335 | 505 | 9.8e-04 | 20.8 |
| 12-30 19:52 | 3x3 | 9.316 | 502 | 9.8e-04 | 20.8 |
| 12-30 19:47 | 3x3 | 9.338 | 506 | 9.8e-04 | 20.8 |
| 12-30 19:42 | 3x3 | 9.339 | 504 | 9.8e-04 | 20.8 |
| 12-30 19:37 | 3x3 | 9.323 | 507 | 9.8e-04 | 20.8 |
| 12-30 19:32 | 3x3 | 9.346 | 494 | 9.8e-04 | 20.8 |
| 12-30 19:27 | 3x3 | 9.343 | 507 | 9.8e-04 | 20.8 |
| 12-30 19:22 | 3x3 | 9.337 | 488 | 9.9e-04 | 20.8 |
| 12-30 19:17 | 3x3 | 9.317 | 502 | 9.9e-04 | 20.8 |
| 12-30 19:12 | 3x3 | 9.325 | 473 | 9.9e-04 | 20.8 |
| 12-30 19:07 | 3x3 | 9.330 | 504 | 9.9e-04 | 20.8 |
| 12-30 19:02 | 3x3 | 9.334 | 505 | 9.9e-04 | 20.8 |
| 12-30 18:57 | 3x3 | 9.355 | 506 | 9.9e-04 | 20.8 |
