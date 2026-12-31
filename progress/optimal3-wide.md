# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-31 02:09 UTC · run 5 · 159,260 training steps · 414 million examples · 13.9 h of training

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
| 12-31 02:05 | 3x3 | 9.315 | 149 | 9.5e-04 | 20.9 |
| 12-31 02:00 | 3x3 | 9.255 | 149 | 9.5e-04 | 20.9 |
| 12-31 01:55 | 3x3 | 9.297 | 142 | 9.5e-04 | 20.9 |
| 12-31 01:50 | 3x3 | 9.268 | 148 | 9.5e-04 | 20.9 |
| 12-31 01:45 | 3x3 | 9.263 | 152 | 9.5e-04 | 20.9 |
| 12-31 01:40 | 3x3 | 9.290 | 142 | 9.5e-04 | 20.9 |
| 12-31 01:35 | 3x3 | 9.312 | 151 | 9.5e-04 | 20.9 |
| 12-31 01:30 | 3x3 | 9.272 | 150 | 9.5e-04 | 20.9 |
| 12-31 01:25 | 3x3 | 9.263 | 154 | 9.6e-04 | 20.9 |
| 12-31 01:20 | 3x3 | 9.318 | 150 | 9.6e-04 | 20.9 |
| 12-31 01:15 | 3x3 | 9.285 | 151 | 9.6e-04 | 20.9 |
| 12-31 01:10 | 3x3 | 9.287 | 151 | 9.6e-04 | 21.0 |
| 12-31 01:05 | 3x3 | 9.266 | 145 | 9.6e-04 | 21.0 |
| 12-31 01:00 | 3x3 | 9.309 | 139 | 9.6e-04 | 21.0 |
| 12-31 00:55 | 3x3 | 9.306 | 138 | 9.6e-04 | 21.0 |
