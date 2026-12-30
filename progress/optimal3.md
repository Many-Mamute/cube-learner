# Cube learner progress: variant `optimal3`

Updated 2026-12-30 18:22 UTC · run 3 · 307,400 training steps · 799 million examples · 6.5 h of training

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
| 12-30 18:17 | 3x3 | 9.367 | 504 | 9.9e-04 | 20.8 |
| 12-30 18:12 | 3x3 | 9.358 | 476 | 9.9e-04 | 20.8 |
| 12-30 18:07 | 3x3 | 9.352 | 506 | 9.9e-04 | 20.8 |
| 12-30 18:02 | 3x3 | 9.375 | 467 | 9.9e-04 | 20.8 |
| 12-30 17:57 | 3x3 | 9.358 | 499 | 9.9e-04 | 20.8 |
| 12-30 17:34 | 3x3 | 9.371 | 778 | 9.9e-04 | 20.9 |
| 12-30 17:29 | 3x3 | 9.360 | 774 | 9.9e-04 | 21.0 |
| 12-30 17:24 | 3x3 | 9.380 | 775 | 9.9e-04 | 20.9 |
| 12-30 17:19 | 3x3 | 9.362 | 769 | 9.9e-04 | 20.9 |
| 12-30 17:14 | 3x3 | 9.389 | 782 | 9.9e-04 | 20.9 |
| 12-30 17:09 | 3x3 | 9.385 | 730 | 9.9e-04 | 20.9 |
| 12-30 17:04 | 3x3 | 9.406 | 793 | 9.9e-04 | 20.9 |
| 12-30 16:59 | 3x3 | 9.390 | 786 | 9.9e-04 | 20.9 |
| 12-30 16:54 | 3x3 | 9.395 | 790 | 9.9e-04 | 20.9 |
| 12-30 16:49 | 3x3 | 9.393 | 772 | 9.9e-04 | 20.9 |
