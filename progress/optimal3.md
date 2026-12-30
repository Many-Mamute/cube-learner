# Cube learner progress: variant `optimal3`

Updated 2026-12-30 16:59 UTC · run 2 · 261,880 training steps · 681 million examples · 5.4 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Compared with optimal | Avg gap to optimal | Solved optimally |
|---|---|---|---|---|---|---|
| 12-30 12:17 | 8,192 | 48/48 | 23.62 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 12-30 16:54 | 3x3 | 9.395 | 790 | 9.9e-04 | 20.9 |
| 12-30 16:49 | 3x3 | 9.393 | 772 | 9.9e-04 | 20.9 |
| 12-30 16:44 | 3x3 | 9.406 | 794 | 9.9e-04 | 20.9 |
| 12-30 16:39 | 3x3 | 9.401 | 797 | 9.9e-04 | 20.9 |
| 12-30 16:34 | 3x3 | 9.418 | 791 | 9.9e-04 | 20.9 |
| 12-30 16:29 | 3x3 | 9.428 | 787 | 9.9e-04 | 20.9 |
| 12-30 16:24 | 3x3 | 9.425 | 799 | 9.9e-04 | 20.9 |
| 12-30 16:19 | 3x3 | 9.430 | 782 | 9.9e-04 | 20.9 |
| 12-30 16:14 | 3x3 | 9.443 | 789 | 9.9e-04 | 21.0 |
| 12-30 16:09 | 3x3 | 9.447 | 775 | 9.9e-04 | 21.0 |
| 12-30 16:04 | 3x3 | 9.420 | 772 | 9.9e-04 | 21.0 |
| 12-30 15:59 | 3x3 | 9.435 | 732 | 9.9e-04 | 20.9 |
| 12-30 15:54 | 3x3 | 9.446 | 782 | 1.0e-03 | 21.0 |
| 12-30 15:49 | 3x3 | 9.454 | 800 | 1.0e-03 | 20.9 |
| 12-30 15:44 | 3x3 | 9.447 | 770 | 1.0e-03 | 20.9 |
