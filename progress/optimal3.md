# Cube learner progress: variant `optimal3`

Updated 2027-01-01 01:58 UTC · run 11 · 1,338,350 training steps · 3,480 million examples · 36.4 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 01-01 00:17 | 8,192 | 24/24 | 22.50 | 20 | 1.75 | 29% |
| 12-31 23:24 | 8,192 | 38/38 | 22.97 | 31 | 2.32 | 16% |
| 12-31 17:51 | 8,192 | 25/25 | 22.80 | 21 | 2.08 | 24% |
| 12-31 12:17 | 8,192 | 47/47 | 23.11 | 37 | 2.43 | 11% |
| 12-31 11:23 | 8,192 | 34/34 | 23.00 | 27 | 2.29 | 15% |
| 12-31 05:50 | 8,192 | 25/25 | 23.28 | 21 | 2.56 | 20% |
| 12-31 00:17 | 8,192 | 30/30 | 23.33 | 0 | 2.80 | 7% |
| 12-30 23:24 | 8,192 | 25/25 | 23.36 | 0 | 2.88 | 12% |
| 12-30 17:51 | 8,192 | 40/40 | 23.02 | 0 | - | - |
| 12-30 12:17 | 8,192 | 48/48 | 23.62 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 01-01 01:53 | 3x3 | 9.037 | 423 | 6.9e-04 | 21.0 |
| 01-01 01:48 | 3x3 | 9.045 | 407 | 6.9e-04 | 21.0 |
| 01-01 01:43 | 3x3 | 9.025 | 428 | 7.0e-04 | 21.0 |
| 01-01 01:38 | 3x3 | 9.038 | 409 | 7.0e-04 | 21.0 |
| 01-01 01:33 | 3x3 | 9.035 | 423 | 7.0e-04 | 21.0 |
| 01-01 01:28 | 3x3 | 9.031 | 422 | 7.0e-04 | 21.0 |
| 01-01 01:23 | 3x3 | 9.022 | 424 | 7.0e-04 | 21.0 |
| 01-01 01:18 | 3x3 | 9.041 | 424 | 7.0e-04 | 21.0 |
| 01-01 01:13 | 3x3 | 9.031 | 427 | 7.0e-04 | 21.0 |
| 01-01 01:08 | 3x3 | 9.020 | 419 | 7.0e-04 | 21.0 |
| 01-01 01:03 | 3x3 | 9.051 | 425 | 7.1e-04 | 21.0 |
| 01-01 00:58 | 3x3 | 9.038 | 423 | 7.1e-04 | 21.0 |
| 01-01 00:53 | 3x3 | 9.042 | 427 | 7.1e-04 | 21.0 |
| 01-01 00:48 | 3x3 | 9.033 | 423 | 7.1e-04 | 21.0 |
| 01-01 00:43 | 3x3 | 9.036 | 425 | 7.1e-04 | 21.0 |
