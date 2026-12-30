# Cube learner progress: variant `optimal3`

Updated 2026-12-30 22:12 UTC · run 3 · 422,880 training steps · 1,099 million examples · 10.4 h of training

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
| 12-30 22:07 | 3x3 | 9.286 | 504 | 9.7e-04 | 20.8 |
| 12-30 22:02 | 3x3 | 9.262 | 491 | 9.7e-04 | 20.8 |
| 12-30 21:57 | 3x3 | 9.259 | 500 | 9.7e-04 | 20.9 |
| 12-30 21:52 | 3x3 | 9.293 | 495 | 9.7e-04 | 20.9 |
| 12-30 21:47 | 3x3 | 9.284 | 507 | 9.7e-04 | 20.8 |
| 12-30 21:42 | 3x3 | 9.301 | 483 | 9.7e-04 | 20.8 |
| 12-30 21:37 | 3x3 | 9.314 | 507 | 9.7e-04 | 20.8 |
| 12-30 21:32 | 3x3 | 9.276 | 491 | 9.8e-04 | 20.8 |
| 12-30 21:27 | 3x3 | 9.287 | 509 | 9.8e-04 | 20.8 |
| 12-30 21:22 | 3x3 | 9.304 | 502 | 9.8e-04 | 20.8 |
| 12-30 21:17 | 3x3 | 9.295 | 507 | 9.8e-04 | 20.8 |
| 12-30 21:12 | 3x3 | 9.297 | 504 | 9.8e-04 | 20.8 |
| 12-30 21:07 | 3x3 | 9.311 | 506 | 9.8e-04 | 20.8 |
| 12-30 21:02 | 3x3 | 9.286 | 503 | 9.8e-04 | 20.8 |
| 12-30 20:57 | 3x3 | 9.302 | 509 | 9.8e-04 | 20.8 |
