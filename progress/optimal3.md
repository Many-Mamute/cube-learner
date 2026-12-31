# Cube learner progress: variant `optimal3`

Updated 2026-12-31 00:17 UTC · run 4 · 476,870 training steps · 1,240 million examples · 12.0 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 12-31 00:17 | 8,192 | 30/30 | 23.33 | 0 | 2.80 | 7% |
| 12-30 23:24 | 8,192 | 25/25 | 23.36 | 0 | 2.88 | 12% |
| 12-30 17:51 | 8,192 | 40/40 | 23.02 | 0 | - | - |
| 12-30 12:17 | 8,192 | 48/48 | 23.62 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 12-31 00:00 | 3x3 | 9.244 | 596 | 9.6e-04 | 21.0 |
| 12-30 23:55 | 3x3 | 9.251 | 603 | 9.6e-04 | 21.0 |
| 12-30 23:50 | 3x3 | 9.243 | 627 | 9.6e-04 | 20.9 |
| 12-30 23:45 | 3x3 | 9.245 | 595 | 9.6e-04 | 21.0 |
| 12-30 23:40 | 3x3 | 9.237 | 579 | 9.6e-04 | 21.0 |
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
