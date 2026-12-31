# Cube learner progress: variant `optimal3`

Updated 2026-12-31 04:28 UTC · run 5 · 600,450 training steps · 1,561 million examples · 16.2 h of training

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
| 12-31 04:24 | 3x3 | 9.196 | 502 | 9.3e-04 | 20.9 |
| 12-31 04:19 | 3x3 | 9.209 | 492 | 9.3e-04 | 20.9 |
| 12-31 04:14 | 3x3 | 9.192 | 493 | 9.3e-04 | 20.9 |
| 12-31 04:09 | 3x3 | 9.183 | 490 | 9.4e-04 | 20.9 |
| 12-31 04:04 | 3x3 | 9.180 | 499 | 9.4e-04 | 20.9 |
| 12-31 03:59 | 3x3 | 9.200 | 470 | 9.4e-04 | 20.9 |
| 12-31 03:54 | 3x3 | 9.192 | 504 | 9.4e-04 | 20.9 |
| 12-31 03:49 | 3x3 | 9.187 | 494 | 9.4e-04 | 20.9 |
| 12-31 03:44 | 3x3 | 9.198 | 494 | 9.4e-04 | 20.9 |
| 12-31 03:39 | 3x3 | 9.201 | 495 | 9.4e-04 | 20.9 |
| 12-31 03:34 | 3x3 | 9.203 | 498 | 9.4e-04 | 20.9 |
| 12-31 03:29 | 3x3 | 9.214 | 487 | 9.4e-04 | 20.9 |
| 12-31 03:24 | 3x3 | 9.188 | 500 | 9.4e-04 | 20.9 |
| 12-31 03:19 | 3x3 | 9.217 | 496 | 9.4e-04 | 20.9 |
| 12-31 03:14 | 3x3 | 9.224 | 501 | 9.4e-04 | 20.9 |
