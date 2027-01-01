# Cube learner progress: variant `optimal3-wide`

Updated 2027-01-01 01:59 UTC · run 11 · 376,290 training steps · 978 million examples · 36.3 h of training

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
| 01-01 01:55 | 3x3 | 9.023 | 155 | 6.9e-04 | 20.9 |
| 01-01 01:50 | 3x3 | 8.951 | 153 | 6.9e-04 | 20.9 |
| 01-01 01:45 | 3x3 | 8.972 | 153 | 7.0e-04 | 20.9 |
| 01-01 01:40 | 3x3 | 8.986 | 144 | 7.0e-04 | 20.9 |
| 01-01 01:35 | 3x3 | 8.969 | 156 | 7.0e-04 | 20.9 |
| 01-01 01:30 | 3x3 | 8.992 | 152 | 7.0e-04 | 20.9 |
| 01-01 01:25 | 3x3 | 8.980 | 156 | 7.0e-04 | 20.9 |
| 01-01 01:20 | 3x3 | 8.986 | 155 | 7.0e-04 | 20.9 |
| 01-01 01:15 | 3x3 | 8.993 | 152 | 7.0e-04 | 20.9 |
| 01-01 01:09 | 3x3 | 9.006 | 151 | 7.0e-04 | 20.9 |
| 01-01 01:04 | 3x3 | 8.989 | 148 | 7.1e-04 | 20.9 |
| 01-01 00:59 | 3x3 | 9.015 | 148 | 7.1e-04 | 20.9 |
| 01-01 00:54 | 3x3 | 9.008 | 151 | 7.1e-04 | 20.9 |
| 01-01 00:49 | 3x3 | 8.985 | 148 | 7.1e-04 | 20.9 |
| 01-01 00:44 | 3x3 | 9.012 | 150 | 7.1e-04 | 20.9 |
