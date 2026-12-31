# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-31 01:09 UTC · run 5 · 150,290 training steps · 391 million examples · 12.9 h of training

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
| 12-31 01:05 | 3x3 | 9.266 | 145 | 9.6e-04 | 21.0 |
| 12-31 01:00 | 3x3 | 9.309 | 139 | 9.6e-04 | 21.0 |
| 12-31 00:55 | 3x3 | 9.306 | 138 | 9.6e-04 | 21.0 |
| 12-31 00:50 | 3x3 | 9.303 | 138 | 9.6e-04 | 21.0 |
| 12-31 00:45 | 3x3 | 9.335 | 143 | 9.6e-04 | 21.0 |
| 12-31 00:40 | 3x3 | 9.287 | 147 | 9.6e-04 | 21.0 |
| 12-31 00:34 | 3x3 | 9.303 | 150 | 9.6e-04 | 20.9 |
| 12-31 00:29 | 3x3 | 9.296 | 134 | 9.6e-04 | 20.9 |
| 12-31 00:24 | 3x3 | 9.297 | 151 | 9.6e-04 | 20.9 |
| 12-31 00:02 | 3x3 | 9.314 | 281 | 9.6e-04 | 21.1 |
| 12-30 23:57 | 3x3 | 9.299 | 278 | 9.6e-04 | 21.1 |
| 12-30 23:52 | 3x3 | 9.296 | 275 | 9.6e-04 | 21.1 |
| 12-30 23:47 | 3x3 | 9.332 | 260 | 9.6e-04 | 21.1 |
| 12-30 23:41 | 3x3 | 9.284 | 234 | 9.6e-04 | 21.1 |
| 12-30 23:36 | 3x3 | 9.334 | 266 | 9.7e-04 | 21.1 |
