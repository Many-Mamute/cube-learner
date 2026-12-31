# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-31 09:23 UTC · run 6 · 226,060 training steps · 588 million examples · 20.9 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 12-31 05:51 | 8,192 | 10/10 | 23.30 | 7 | 2.40 | 20% |
| 12-31 00:18 | 8,192 | 17/17 | 22.76 | 0 | 2.12 | 24% |
| 12-30 23:25 | 8,192 | 17/17 | 23.12 | 0 | 2.47 | 18% |
| 12-30 17:51 | 8,192 | 7/7 | 24.14 | 0 | - | - |
| 12-30 12:18 | 8,192 | 9/9 | 24.22 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 12-31 09:19 | 3x3 | 9.135 | 154 | 8.9e-04 | 21.0 |
| 12-31 09:14 | 3x3 | 9.182 | 155 | 8.9e-04 | 21.0 |
| 12-31 09:09 | 3x3 | 9.161 | 156 | 8.9e-04 | 21.0 |
| 12-31 09:04 | 3x3 | 9.179 | 154 | 8.9e-04 | 21.0 |
| 12-31 08:59 | 3x3 | 9.132 | 157 | 8.9e-04 | 21.0 |
| 12-31 08:54 | 3x3 | 9.145 | 158 | 8.9e-04 | 21.0 |
| 12-31 08:49 | 3x3 | 9.170 | 157 | 9.0e-04 | 21.0 |
| 12-31 08:43 | 3x3 | 9.146 | 159 | 9.0e-04 | 21.0 |
| 12-31 08:38 | 3x3 | 9.134 | 161 | 9.0e-04 | 21.0 |
| 12-31 08:33 | 3x3 | 9.212 | 158 | 9.0e-04 | 21.0 |
| 12-31 08:28 | 3x3 | 9.169 | 158 | 9.0e-04 | 21.0 |
| 12-31 08:23 | 3x3 | 9.190 | 150 | 9.0e-04 | 21.0 |
| 12-31 08:18 | 3x3 | 9.210 | 161 | 9.0e-04 | 21.0 |
| 12-31 08:13 | 3x3 | 9.224 | 161 | 9.0e-04 | 21.0 |
| 12-31 08:08 | 3x3 | 9.151 | 162 | 9.0e-04 | 21.0 |
