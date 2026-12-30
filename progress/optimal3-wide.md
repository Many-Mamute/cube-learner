# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-30 15:30 UTC · run 2 · 29,300 training steps · 76 million examples · 3.9 h of training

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
| 12-30 15:25 | 3x3 | 9.824 | 120 | 1.0e-03 | 20.9 |
| 12-30 15:20 | 3x3 | 9.825 | 119 | 1.0e-03 | 20.9 |
| 12-30 15:15 | 3x3 | 9.847 | 119 | 1.0e-03 | 20.9 |
| 12-30 15:10 | 3x3 | 9.841 | 118 | 1.0e-03 | 20.9 |
| 12-30 15:05 | 3x3 | 9.877 | 120 | 1.0e-03 | 20.9 |
| 12-30 15:00 | 3x3 | 9.834 | 119 | 1.0e-03 | 20.9 |
| 12-30 14:55 | 3x3 | 9.884 | 119 | 1.0e-03 | 20.9 |
| 12-30 14:50 | 3x3 | 9.831 | 118 | 1.0e-03 | 20.9 |
| 12-30 14:45 | 3x3 | 9.850 | 120 | 1.0e-03 | 20.9 |
| 12-30 14:40 | 3x3 | 9.867 | 113 | 1.0e-03 | 20.9 |
| 12-30 14:35 | 3x3 | 9.911 | 119 | 1.0e-03 | 20.9 |
| 12-30 14:30 | 3x3 | 9.870 | 118 | 1.0e-03 | 20.8 |
| 12-30 14:25 | 3x3 | 9.927 | 120 | 1.0e-03 | 20.8 |
| 12-30 14:20 | 3x3 | 9.987 | 119 | 1.0e-03 | 20.8 |
| 12-30 14:15 | 3x3 | 9.943 | 119 | 1.0e-03 | 20.8 |
