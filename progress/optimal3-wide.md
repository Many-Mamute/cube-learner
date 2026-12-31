# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-31 03:19 UTC · run 5 · 170,030 training steps · 442 million examples · 15.0 h of training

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
| 12-31 03:15 | 3x3 | 9.239 | 154 | 9.4e-04 | 20.9 |
| 12-31 03:10 | 3x3 | 9.217 | 155 | 9.4e-04 | 20.9 |
| 12-31 03:05 | 3x3 | 9.241 | 155 | 9.4e-04 | 20.9 |
| 12-31 03:00 | 3x3 | 9.281 | 154 | 9.4e-04 | 20.9 |
| 12-31 02:55 | 3x3 | 9.233 | 158 | 9.4e-04 | 20.9 |
| 12-31 02:50 | 3x3 | 9.252 | 154 | 9.5e-04 | 20.9 |
| 12-31 02:45 | 3x3 | 9.257 | 155 | 9.5e-04 | 20.9 |
| 12-31 02:40 | 3x3 | 9.252 | 144 | 9.5e-04 | 20.9 |
| 12-31 02:35 | 3x3 | 9.221 | 155 | 9.5e-04 | 20.9 |
| 12-31 02:30 | 3x3 | 9.243 | 153 | 9.5e-04 | 20.9 |
| 12-31 02:25 | 3x3 | 9.256 | 155 | 9.5e-04 | 20.9 |
| 12-31 02:20 | 3x3 | 9.247 | 149 | 9.5e-04 | 20.9 |
| 12-31 02:15 | 3x3 | 9.275 | 153 | 9.5e-04 | 20.9 |
| 12-31 02:10 | 3x3 | 9.262 | 150 | 9.5e-04 | 20.9 |
| 12-31 02:05 | 3x3 | 9.315 | 149 | 9.5e-04 | 20.9 |
