# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-30 16:30 UTC · run 2 · 36,390 training steps · 95 million examples · 4.9 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Compared with optimal | Avg gap to optimal | Solved optimally |
|---|---|---|---|---|---|---|
| 12-30 12:18 | 8,192 | 9/9 | 24.22 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 12-30 16:26 | 3x3 | 9.710 | 118 | 9.9e-04 | 20.9 |
| 12-30 16:21 | 3x3 | 9.784 | 118 | 9.9e-04 | 20.9 |
| 12-30 16:16 | 3x3 | 9.732 | 118 | 9.9e-04 | 20.9 |
| 12-30 16:11 | 3x3 | 9.751 | 119 | 9.9e-04 | 20.9 |
| 12-30 16:06 | 3x3 | 9.767 | 119 | 9.9e-04 | 20.9 |
| 12-30 16:01 | 3x3 | 9.790 | 114 | 9.9e-04 | 20.9 |
| 12-30 15:56 | 3x3 | 9.788 | 120 | 1.0e-03 | 20.9 |
| 12-30 15:51 | 3x3 | 9.777 | 114 | 1.0e-03 | 20.9 |
| 12-30 15:46 | 3x3 | 9.771 | 121 | 1.0e-03 | 20.9 |
| 12-30 15:41 | 3x3 | 9.808 | 118 | 1.0e-03 | 20.9 |
| 12-30 15:36 | 3x3 | 9.832 | 119 | 1.0e-03 | 20.9 |
| 12-30 15:31 | 3x3 | 9.815 | 119 | 1.0e-03 | 20.9 |
| 12-30 15:25 | 3x3 | 9.824 | 120 | 1.0e-03 | 20.9 |
| 12-30 15:20 | 3x3 | 9.825 | 119 | 1.0e-03 | 20.9 |
| 12-30 15:15 | 3x3 | 9.847 | 119 | 1.0e-03 | 20.9 |
