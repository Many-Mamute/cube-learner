# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-31 05:10 UTC · run 5 · 187,540 training steps · 488 million examples · 16.9 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 12-31 00:18 | 8,192 | 17/17 | 22.76 | 0 | 2.12 | 24% |
| 12-30 23:25 | 8,192 | 17/17 | 23.12 | 0 | 2.47 | 18% |
| 12-30 17:51 | 8,192 | 7/7 | 24.14 | 0 | - | - |
| 12-30 12:18 | 8,192 | 9/9 | 24.22 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 12-31 05:06 | 3x3 | 9.207 | 160 | 9.3e-04 | 21.0 |
| 12-31 05:01 | 3x3 | 9.194 | 149 | 9.3e-04 | 21.0 |
| 12-31 04:56 | 3x3 | 9.215 | 162 | 9.3e-04 | 20.9 |
| 12-31 04:51 | 3x3 | 9.228 | 161 | 9.3e-04 | 20.9 |
| 12-31 04:46 | 3x3 | 9.234 | 164 | 9.3e-04 | 20.9 |
| 12-31 04:41 | 3x3 | 9.223 | 162 | 9.3e-04 | 20.9 |
| 12-31 04:36 | 3x3 | 9.222 | 161 | 9.3e-04 | 20.9 |
| 12-31 04:31 | 3x3 | 9.248 | 159 | 9.3e-04 | 20.9 |
| 12-31 04:26 | 3x3 | 9.217 | 160 | 9.3e-04 | 20.9 |
| 12-31 04:21 | 3x3 | 9.211 | 155 | 9.3e-04 | 20.9 |
| 12-31 04:16 | 3x3 | 9.251 | 157 | 9.3e-04 | 20.9 |
| 12-31 04:11 | 3x3 | 9.283 | 161 | 9.4e-04 | 20.9 |
| 12-31 04:06 | 3x3 | 9.229 | 164 | 9.4e-04 | 20.9 |
| 12-31 04:01 | 3x3 | 9.261 | 161 | 9.4e-04 | 20.9 |
| 12-31 03:56 | 3x3 | 9.232 | 159 | 9.4e-04 | 20.9 |
