# Cube learner progress: variant `optimal3-wide`

Updated 2026-12-31 16:59 UTC · run 8 · 280,550 training steps · 729 million examples · 28.0 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 12-31 12:17 | 8,192 | 8/8 | 23.62 | 5 | 2.75 | 12% |
| 12-31 11:25 | 8,192 | 10/10 | 23.30 | 7 | 2.40 | 20% |
| 12-31 05:51 | 8,192 | 10/10 | 23.30 | 7 | 2.40 | 20% |
| 12-31 00:18 | 8,192 | 17/17 | 22.76 | 0 | 2.12 | 24% |
| 12-30 23:25 | 8,192 | 17/17 | 23.12 | 0 | 2.47 | 18% |
| 12-30 17:51 | 8,192 | 7/7 | 24.14 | 0 | - | - |
| 12-30 12:18 | 8,192 | 9/9 | 24.22 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 12-31 16:56 | 3x3 | 9.118 | 122 | 8.1e-04 | 21.0 |
| 12-31 16:51 | 3x3 | 9.078 | 119 | 8.1e-04 | 21.0 |
| 12-31 16:46 | 3x3 | 9.086 | 121 | 8.1e-04 | 21.0 |
| 12-31 16:41 | 3x3 | 9.079 | 121 | 8.1e-04 | 21.0 |
| 12-31 16:36 | 3x3 | 9.096 | 121 | 8.1e-04 | 21.0 |
| 12-31 16:31 | 3x3 | 9.082 | 118 | 8.1e-04 | 21.0 |
| 12-31 16:26 | 3x3 | 9.124 | 120 | 8.2e-04 | 21.0 |
| 12-31 16:21 | 3x3 | 9.084 | 122 | 8.2e-04 | 21.0 |
| 12-31 16:15 | 3x3 | 9.087 | 120 | 8.2e-04 | 21.0 |
| 12-31 16:10 | 3x3 | 9.105 | 121 | 8.2e-04 | 21.0 |
| 12-31 16:05 | 3x3 | 9.074 | 117 | 8.2e-04 | 21.0 |
| 12-31 16:00 | 3x3 | 9.113 | 117 | 8.2e-04 | 21.0 |
| 12-31 15:55 | 3x3 | 9.071 | 119 | 8.2e-04 | 21.0 |
| 12-31 15:50 | 3x3 | 9.127 | 107 | 8.2e-04 | 21.0 |
| 12-31 15:45 | 3x3 | 9.078 | 115 | 8.2e-04 | 21.0 |
