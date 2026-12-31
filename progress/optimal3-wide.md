# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-31 10:33 UTC · run 6 · 237,090 training steps · 616 million examples · 22.0 h of training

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
| 12-31 10:29 | 3x3 | 9.143 | 161 | 8.8e-04 | 21.0 |
| 12-31 10:24 | 3x3 | 9.157 | 160 | 8.8e-04 | 21.0 |
| 12-31 10:19 | 3x3 | 9.134 | 161 | 8.8e-04 | 21.0 |
| 12-31 10:14 | 3x3 | 9.145 | 158 | 8.8e-04 | 21.0 |
| 12-31 10:09 | 3x3 | 9.125 | 156 | 8.8e-04 | 21.0 |
| 12-31 10:04 | 3x3 | 9.140 | 152 | 8.8e-04 | 21.0 |
| 12-31 09:59 | 3x3 | 9.148 | 155 | 8.8e-04 | 21.0 |
| 12-31 09:54 | 3x3 | 9.155 | 149 | 8.8e-04 | 21.0 |
| 12-31 09:49 | 3x3 | 9.168 | 155 | 8.9e-04 | 21.0 |
| 12-31 09:44 | 3x3 | 9.173 | 160 | 8.9e-04 | 21.0 |
| 12-31 09:39 | 3x3 | 9.160 | 163 | 8.9e-04 | 21.0 |
| 12-31 09:34 | 3x3 | 9.151 | 149 | 8.9e-04 | 21.0 |
| 12-31 09:29 | 3x3 | 9.168 | 160 | 8.9e-04 | 21.0 |
| 12-31 09:24 | 3x3 | 9.142 | 155 | 8.9e-04 | 21.0 |
| 12-31 09:19 | 3x3 | 9.135 | 154 | 8.9e-04 | 21.0 |
