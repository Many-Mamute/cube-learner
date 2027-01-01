# Cube learner progress: variant `optimal3-wide`

Updated 2027-01-01 05:51 UTC · run 11 · 409,660 training steps · 1,065 million examples · 40.0 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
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
| 01-01 05:36 | 3x3 | 8.950 | 157 | 6.4e-04 | 20.9 |
| 01-01 05:31 | 3x3 | 8.937 | 153 | 6.4e-04 | 20.9 |
| 01-01 05:26 | 3x3 | 8.968 | 155 | 6.4e-04 | 20.9 |
| 01-01 05:21 | 3x3 | 8.990 | 150 | 6.4e-04 | 20.9 |
| 01-01 05:16 | 3x3 | 8.950 | 149 | 6.4e-04 | 20.9 |
| 01-01 05:11 | 3x3 | 8.961 | 147 | 6.4e-04 | 20.9 |
| 01-01 05:06 | 3x3 | 8.973 | 153 | 6.5e-04 | 20.9 |
| 01-01 05:01 | 3x3 | 8.959 | 140 | 6.5e-04 | 20.9 |
| 01-01 04:56 | 3x3 | 8.979 | 154 | 6.5e-04 | 20.9 |
| 01-01 04:51 | 3x3 | 8.961 | 152 | 6.5e-04 | 21.0 |
| 01-01 04:46 | 3x3 | 9.001 | 156 | 6.5e-04 | 20.9 |
| 01-01 04:41 | 3x3 | 8.994 | 150 | 6.5e-04 | 20.9 |
| 01-01 04:36 | 3x3 | 8.925 | 150 | 6.5e-04 | 20.9 |
| 01-01 04:31 | 3x3 | 8.963 | 155 | 6.5e-04 | 20.9 |
| 01-01 04:26 | 3x3 | 8.945 | 156 | 6.6e-04 | 20.9 |
