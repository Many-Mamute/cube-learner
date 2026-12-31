# Cube learner progress: variant `optimal3`

Updated 2026-12-31 01:18 UTC · run 5 · 506,540 training steps · 1,317 million examples · 13.0 h of training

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
| 12-31 01:13 | 3x3 | 9.235 | 497 | 9.6e-04 | 20.9 |
| 12-31 01:08 | 3x3 | 9.242 | 498 | 9.6e-04 | 20.9 |
| 12-31 01:03 | 3x3 | 9.240 | 499 | 9.6e-04 | 20.9 |
| 12-31 00:58 | 3x3 | 9.228 | 500 | 9.6e-04 | 20.9 |
| 12-31 00:53 | 3x3 | 9.232 | 505 | 9.6e-04 | 20.9 |
| 12-31 00:48 | 3x3 | 9.247 | 502 | 9.6e-04 | 20.9 |
| 12-31 00:43 | 3x3 | 9.232 | 498 | 9.6e-04 | 20.9 |
| 12-31 00:38 | 3x3 | 9.235 | 494 | 9.6e-04 | 20.9 |
| 12-31 00:33 | 3x3 | 9.247 | 447 | 9.6e-04 | 20.9 |
| 12-31 00:28 | 3x3 | 9.235 | 493 | 9.6e-04 | 20.9 |
| 12-31 00:23 | 3x3 | 9.264 | 498 | 9.6e-04 | 20.9 |
| 12-31 00:00 | 3x3 | 9.244 | 596 | 9.6e-04 | 21.0 |
| 12-30 23:55 | 3x3 | 9.251 | 603 | 9.6e-04 | 21.0 |
| 12-30 23:50 | 3x3 | 9.243 | 627 | 9.6e-04 | 20.9 |
| 12-30 23:45 | 3x3 | 9.245 | 595 | 9.6e-04 | 21.0 |
