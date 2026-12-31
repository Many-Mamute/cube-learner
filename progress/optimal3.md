# Cube learner progress: variant `optimal3`

Updated 2026-12-31 03:08 UTC · run 5 · 560,920 training steps · 1,458 million examples · 14.9 h of training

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
| 12-31 03:04 | 3x3 | 9.200 | 498 | 9.4e-04 | 20.8 |
| 12-31 02:59 | 3x3 | 9.210 | 502 | 9.4e-04 | 20.8 |
| 12-31 02:54 | 3x3 | 9.212 | 501 | 9.4e-04 | 20.9 |
| 12-31 02:49 | 3x3 | 9.207 | 468 | 9.5e-04 | 20.9 |
| 12-31 02:43 | 3x3 | 9.199 | 495 | 9.5e-04 | 20.9 |
| 12-31 02:38 | 3x3 | 9.194 | 479 | 9.5e-04 | 20.9 |
| 12-31 02:33 | 3x3 | 9.222 | 491 | 9.5e-04 | 20.9 |
| 12-31 02:28 | 3x3 | 9.235 | 495 | 9.5e-04 | 20.9 |
| 12-31 02:23 | 3x3 | 9.234 | 506 | 9.5e-04 | 20.9 |
| 12-31 02:18 | 3x3 | 9.226 | 494 | 9.5e-04 | 20.9 |
| 12-31 02:13 | 3x3 | 9.225 | 490 | 9.5e-04 | 20.9 |
| 12-31 02:08 | 3x3 | 9.196 | 480 | 9.5e-04 | 20.9 |
| 12-31 02:03 | 3x3 | 9.222 | 498 | 9.5e-04 | 20.9 |
| 12-31 01:58 | 3x3 | 9.218 | 491 | 9.5e-04 | 20.9 |
| 12-31 01:53 | 3x3 | 9.202 | 493 | 9.5e-04 | 20.9 |
