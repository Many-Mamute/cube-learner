# Cube learner progress: variant `optimal3`

Updated 2026-12-30 14:38 UTC · run 2 · 153,000 training steps · 398 million examples · 3.1 h of training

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
| 12-30 14:34 | 3x3 | 9.538 | 820 | 1.0e-03 | 20.9 |
| 12-30 14:29 | 3x3 | 9.546 | 807 | 1.0e-03 | 20.9 |
| 12-30 14:24 | 3x3 | 9.543 | 796 | 1.0e-03 | 20.9 |
| 12-30 14:19 | 3x3 | 9.561 | 792 | 1.0e-03 | 20.9 |
| 12-30 14:14 | 3x3 | 9.576 | 798 | 1.0e-03 | 20.9 |
| 12-30 14:09 | 3x3 | 9.582 | 765 | 1.0e-03 | 20.9 |
| 12-30 14:04 | 3x3 | 9.577 | 804 | 1.0e-03 | 20.9 |
| 12-30 13:59 | 3x3 | 9.601 | 761 | 1.0e-03 | 20.9 |
| 12-30 13:54 | 3x3 | 9.599 | 779 | 1.0e-03 | 20.9 |
| 12-30 13:49 | 3x3 | 9.621 | 759 | 1.0e-03 | 20.9 |
| 12-30 13:44 | 3x3 | 9.625 | 793 | 1.0e-03 | 20.9 |
| 12-30 13:39 | 3x3 | 9.655 | 765 | 1.0e-03 | 20.9 |
| 12-30 13:34 | 3x3 | 9.649 | 806 | 1.0e-03 | 20.9 |
| 12-30 13:29 | 3x3 | 9.679 | 793 | 1.0e-03 | 20.9 |
| 12-30 13:24 | 3x3 | 9.679 | 801 | 1.0e-03 | 20.9 |
