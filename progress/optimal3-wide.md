# Cube learner progress: variant `optimal3-wide`

Updated 2027-01-01 14:20 UTC · run 14 · 502,610 training steps · 1,307 million examples · 48.0 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 01-01 12:18 | 8,192 | 9/9 | 23.11 | 6 | 2.22 | 33% |
| 01-01 11:25 | 8,192 | 12/12 | 22.75 | 9 | 1.83 | 42% |
| 01-01 05:51 | 8,192 | 10/10 | 22.90 | 7 | 2.00 | 40% |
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
| 01-01 14:15 | 3x3 | 8.911 | 215 | 5.1e-04 | 21.0 |
| 01-01 14:10 | 3x3 | 8.880 | 214 | 5.1e-04 | 21.0 |
| 01-01 14:05 | 3x3 | 8.912 | 216 | 5.1e-04 | 21.0 |
| 01-01 14:00 | 3x3 | 8.923 | 212 | 5.2e-04 | 21.0 |
| 01-01 13:55 | 3x3 | 8.920 | 215 | 5.2e-04 | 21.0 |
| 01-01 13:50 | 3x3 | 8.898 | 211 | 5.2e-04 | 21.0 |
| 01-01 13:45 | 3x3 | 8.893 | 214 | 5.2e-04 | 21.0 |
| 01-01 13:40 | 3x3 | 8.917 | 202 | 5.2e-04 | 21.0 |
| 01-01 13:35 | 3x3 | 8.913 | 217 | 5.2e-04 | 21.0 |
| 01-01 13:30 | 3x3 | 8.922 | 212 | 5.2e-04 | 21.0 |
| 01-01 13:25 | 3x3 | 8.930 | 214 | 5.3e-04 | 21.0 |
| 01-01 13:20 | 3x3 | 8.948 | 210 | 5.3e-04 | 21.0 |
| 01-01 13:15 | 3x3 | 8.898 | 211 | 5.3e-04 | 21.0 |
| 01-01 13:10 | 3x3 | 8.903 | 211 | 5.3e-04 | 21.0 |
| 01-01 13:05 | 3x3 | 8.877 | 214 | 5.3e-04 | 21.0 |
