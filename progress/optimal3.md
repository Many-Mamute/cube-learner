# Cube learner progress: variant `optimal3`

Updated 2026-12-30 13:48 UTC · run 2 · 113,520 training steps · 295 million examples · 2.2 h of training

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
| 12-30 13:44 | 3x3 | 9.625 | 793 | 1.0e-03 | 20.9 |
| 12-30 13:39 | 3x3 | 9.655 | 765 | 1.0e-03 | 20.9 |
| 12-30 13:34 | 3x3 | 9.649 | 806 | 1.0e-03 | 20.9 |
| 12-30 13:29 | 3x3 | 9.679 | 793 | 1.0e-03 | 20.9 |
| 12-30 13:24 | 3x3 | 9.679 | 801 | 1.0e-03 | 20.9 |
| 12-30 13:19 | 3x3 | 9.687 | 822 | 1.0e-03 | 20.9 |
| 12-30 13:14 | 3x3 | 9.690 | 813 | 1.0e-03 | 20.9 |
| 12-30 13:09 | 3x3 | 9.726 | 806 | 1.0e-03 | 20.9 |
| 12-30 13:04 | 3x3 | 9.736 | 815 | 1.0e-03 | 20.9 |
| 12-30 12:59 | 3x3 | 9.750 | 797 | 1.0e-03 | 20.9 |
| 12-30 12:54 | 3x3 | 9.769 | 816 | 1.0e-03 | 20.9 |
| 12-30 12:49 | 3x3 | 9.775 | 811 | 1.0e-03 | 20.9 |
| 12-30 12:44 | 3x3 | 9.791 | 790 | 1.0e-03 | 20.9 |
| 12-30 12:39 | 3x3 | 9.817 | 796 | 1.0e-03 | 20.9 |
| 12-30 12:33 | 3x3 | 9.829 | 751 | 1.0e-03 | 20.9 |
