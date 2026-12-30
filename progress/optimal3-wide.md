# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-30 12:59 UTC · run 2 · 11,480 training steps · 30 million examples · 1.4 h of training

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
| 12-30 12:54 | 3x3 | 10.141 | 119 | 1.0e-03 | 20.6 |
| 12-30 12:49 | 3x3 | 10.201 | 119 | 1.0e-03 | 20.6 |
| 12-30 12:44 | 3x3 | 10.205 | 120 | 1.0e-03 | 20.6 |
| 12-30 12:39 | 3x3 | 10.218 | 119 | 1.0e-03 | 20.6 |
| 12-30 12:34 | 3x3 | 10.213 | 106 | 1.0e-03 | 20.6 |
| 12-30 12:29 | 3x3 | 10.298 | 120 | 1.0e-03 | 20.6 |
| 12-30 12:24 | 3x3 | 10.340 | 119 | 1.0e-03 | 20.6 |
| 12-30 12:03 | 3x3 | 10.433 | 159 | 1.0e-03 | 20.7 |
| 12-30 11:58 | 3x3 | 10.493 | 159 | 1.0e-03 | 20.7 |
| 12-30 11:53 | 3x3 | 10.539 | 160 | 1.0e-03 | 20.7 |
| 12-30 11:48 | 3x3 | 10.723 | 160 | 1.0e-03 | 20.8 |
| 12-30 11:43 | 3x3 | 10.945 | 153 | 1.0e-03 | 20.7 |
| 12-30 11:38 | 3x3 | 11.254 | 157 | 1.0e-03 | 20.7 |
| 12-30 11:33 | 3x3 | 11.840 | 146 | 1.0e-03 | 20.6 |
| 12-30 11:27 | 3x3 | 14.187 | 164 | 1.0e-03 | 20.4 |
