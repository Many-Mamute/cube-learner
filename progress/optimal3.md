# Cube learner progress: variant `optimal3`

Updated 2026-12-30 12:58 UTC · run 2 · 73,530 training steps · 191 million examples · 1.4 h of training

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
| 12-30 12:54 | 3x3 | 9.769 | 816 | 1.0e-03 | 20.9 |
| 12-30 12:49 | 3x3 | 9.775 | 811 | 1.0e-03 | 20.9 |
| 12-30 12:44 | 3x3 | 9.791 | 790 | 1.0e-03 | 20.9 |
| 12-30 12:39 | 3x3 | 9.817 | 796 | 1.0e-03 | 20.9 |
| 12-30 12:33 | 3x3 | 9.829 | 751 | 1.0e-03 | 20.9 |
| 12-30 12:28 | 3x3 | 9.873 | 808 | 1.0e-03 | 20.9 |
| 12-30 12:23 | 3x3 | 9.878 | 812 | 1.0e-03 | 20.8 |
| 12-30 12:03 | 3x3 | 9.932 | 967 | 1.0e-03 | 20.8 |
| 12-30 11:58 | 3x3 | 9.970 | 981 | 1.0e-03 | 20.8 |
| 12-30 11:53 | 3x3 | 10.020 | 931 | 1.0e-03 | 20.8 |
| 12-30 11:48 | 3x3 | 10.083 | 985 | 1.0e-03 | 20.8 |
| 12-30 11:43 | 3x3 | 10.147 | 968 | 1.0e-03 | 20.7 |
| 12-30 11:38 | 3x3 | 10.269 | 988 | 1.0e-03 | 20.6 |
| 12-30 11:33 | 3x3 | 10.500 | 909 | 1.0e-03 | 20.6 |
| 12-30 11:28 | 3x3 | 11.603 | 1002 | 1.0e-03 | 20.5 |
