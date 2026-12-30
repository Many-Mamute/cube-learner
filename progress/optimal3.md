# Cube learner progress: variant `optimal3`

Updated 2026-12-30 23:35 UTC · run 4 · 458,850 training steps · 1,193 million examples · 11.5 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 12-30 23:24 | 8,192 | 25/25 | 23.36 | 0 | 2.88 | 12% |
| 12-30 17:51 | 8,192 | 40/40 | 23.02 | 0 | - | - |
| 12-30 12:17 | 8,192 | 48/48 | 23.62 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 12-30 23:35 | 3x3 | 9.248 | 613 | 9.7e-04 | 21.0 |
| 12-30 23:30 | 3x3 | 9.260 | 596 | 9.7e-04 | 21.0 |
| 12-30 23:08 | 3x3 | 9.244 | 505 | 9.7e-04 | 20.8 |
| 12-30 23:03 | 3x3 | 9.247 | 499 | 9.7e-04 | 20.8 |
| 12-30 22:58 | 3x3 | 9.280 | 506 | 9.7e-04 | 20.8 |
| 12-30 22:53 | 3x3 | 9.272 | 484 | 9.7e-04 | 20.8 |
| 12-30 22:48 | 3x3 | 9.269 | 507 | 9.7e-04 | 20.8 |
| 12-30 22:43 | 3x3 | 9.259 | 493 | 9.7e-04 | 20.8 |
| 12-30 22:38 | 3x3 | 9.265 | 508 | 9.7e-04 | 20.8 |
| 12-30 22:33 | 3x3 | 9.272 | 504 | 9.7e-04 | 20.8 |
| 12-30 22:28 | 3x3 | 9.258 | 502 | 9.7e-04 | 20.9 |
| 12-30 22:23 | 3x3 | 9.281 | 500 | 9.7e-04 | 20.8 |
| 12-30 22:18 | 3x3 | 9.269 | 502 | 9.7e-04 | 20.8 |
| 12-30 22:13 | 3x3 | 9.287 | 497 | 9.7e-04 | 20.8 |
| 12-30 22:07 | 3x3 | 9.286 | 504 | 9.7e-04 | 20.8 |
