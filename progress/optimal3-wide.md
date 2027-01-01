# Cube learner progress: variant `optimal3-wide`

Updated 2027-01-01 00:49 UTC · run 11 · 365,610 training steps · 951 million examples · 35.2 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 01-01 00:18 | 8,192 | 10/10 | 22.90 | 7 | 2.00 | 40% |
| 12-31 23:25 | 8,192 | 14/14 | 22.86 | 11 | 2.00 | 36% |
| 12-31 17:51 | 8,192 | 8/8 | 23.12 | 5 | 2.25 | 25% |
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
| 01-01 00:44 | 3x3 | 9.012 | 150 | 7.1e-04 | 20.9 |
| 01-01 00:39 | 3x3 | 9.004 | 152 | 7.1e-04 | 20.9 |
| 01-01 00:34 | 3x3 | 9.039 | 156 | 7.1e-04 | 20.9 |
| 01-01 00:29 | 3x3 | 9.018 | 139 | 7.1e-04 | 20.9 |
| 01-01 00:24 | 3x3 | 9.043 | 153 | 7.2e-04 | 20.9 |
| 01-01 00:02 | 3x3 | 9.025 | 157 | 7.2e-04 | 20.9 |
| 12-31 23:57 | 3x3 | 8.979 | 158 | 7.2e-04 | 20.9 |
| 12-31 23:52 | 3x3 | 8.993 | 156 | 7.2e-04 | 20.9 |
| 12-31 23:47 | 3x3 | 9.037 | 150 | 7.2e-04 | 20.9 |
| 12-31 23:42 | 3x3 | 9.014 | 156 | 7.2e-04 | 20.9 |
| 12-31 23:36 | 3x3 | 8.999 | 139 | 7.2e-04 | 20.9 |
| 12-31 23:31 | 3x3 | 9.018 | 151 | 7.3e-04 | 20.9 |
| 12-31 23:09 | 3x3 | 8.988 | 233 | 7.3e-04 | 21.0 |
| 12-31 23:04 | 3x3 | 9.037 | 231 | 7.3e-04 | 21.0 |
| 12-31 22:59 | 3x3 | 9.018 | 234 | 7.3e-04 | 21.0 |
