# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-31 08:33 UTC · run 6 · 218,200 training steps · 567 million examples · 20.0 h of training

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
| 12-31 08:28 | 3x3 | 9.169 | 158 | 9.0e-04 | 21.0 |
| 12-31 08:23 | 3x3 | 9.190 | 150 | 9.0e-04 | 21.0 |
| 12-31 08:18 | 3x3 | 9.210 | 161 | 9.0e-04 | 21.0 |
| 12-31 08:13 | 3x3 | 9.224 | 161 | 9.0e-04 | 21.0 |
| 12-31 08:08 | 3x3 | 9.151 | 162 | 9.0e-04 | 21.0 |
| 12-31 08:03 | 3x3 | 9.156 | 161 | 9.0e-04 | 21.0 |
| 12-31 07:58 | 3x3 | 9.183 | 162 | 9.0e-04 | 21.0 |
| 12-31 07:53 | 3x3 | 9.184 | 162 | 9.0e-04 | 21.0 |
| 12-31 07:48 | 3x3 | 9.179 | 164 | 9.1e-04 | 21.0 |
| 12-31 07:43 | 3x3 | 9.202 | 162 | 9.1e-04 | 21.0 |
| 12-31 07:38 | 3x3 | 9.195 | 162 | 9.1e-04 | 21.0 |
| 12-31 07:33 | 3x3 | 9.173 | 153 | 9.1e-04 | 21.0 |
| 12-31 07:28 | 3x3 | 9.206 | 164 | 9.1e-04 | 21.0 |
| 12-31 07:23 | 3x3 | 9.202 | 158 | 9.1e-04 | 21.0 |
| 12-31 07:18 | 3x3 | 9.173 | 163 | 9.1e-04 | 21.0 |
