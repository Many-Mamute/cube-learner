# Cube learner progress: variant `optimal3-wide`

Updated 2027-01-01 07:13 UTC · run 12 · 425,240 training steps · 1,106 million examples · 41.3 h of training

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
| 01-01 07:09 | 3x3 | 8.943 | 197 | 6.2e-04 | 21.1 |
| 01-01 07:04 | 3x3 | 8.931 | 195 | 6.2e-04 | 21.1 |
| 01-01 06:59 | 3x3 | 8.984 | 196 | 6.2e-04 | 21.1 |
| 01-01 06:53 | 3x3 | 8.934 | 195 | 6.2e-04 | 21.1 |
| 01-01 06:48 | 3x3 | 8.951 | 197 | 6.2e-04 | 21.1 |
| 01-01 06:43 | 3x3 | 8.940 | 195 | 6.2e-04 | 21.1 |
| 01-01 06:38 | 3x3 | 8.993 | 197 | 6.3e-04 | 21.1 |
| 01-01 06:33 | 3x3 | 8.962 | 195 | 6.3e-04 | 21.1 |
| 01-01 06:28 | 3x3 | 8.958 | 197 | 6.3e-04 | 21.1 |
| 01-01 06:23 | 3x3 | 8.952 | 193 | 6.3e-04 | 21.1 |
| 01-01 06:18 | 3x3 | 8.974 | 197 | 6.3e-04 | 21.1 |
| 01-01 06:13 | 3x3 | 8.931 | 196 | 6.3e-04 | 21.1 |
| 01-01 06:08 | 3x3 | 8.977 | 197 | 6.3e-04 | 21.1 |
| 01-01 06:03 | 3x3 | 8.940 | 175 | 6.3e-04 | 21.1 |
| 01-01 05:58 | 3x3 | 8.971 | 197 | 6.4e-04 | 21.1 |
