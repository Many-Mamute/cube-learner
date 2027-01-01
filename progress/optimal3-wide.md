# Cube learner progress: variant `optimal3-wide`

Updated 2027-01-01 18:53 UTC · run 15 · 574,620 training steps · 1,494 million examples · 52.3 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 01-01 17:51 | 8,192 | 13/13 | 22.54 | 10 | 1.69 | 46% |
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
| 01-01 18:48 | 3x3 | 8.862 | 508 | 4.4e-04 | 21.0 |
| 01-01 18:43 | 3x3 | 8.867 | 496 | 4.4e-04 | 21.1 |
| 01-01 18:38 | 3x3 | 8.880 | 500 | 4.5e-04 | 21.1 |
| 01-01 18:33 | 3x3 | 8.876 | 509 | 4.5e-04 | 21.2 |
| 01-01 18:28 | 3x3 | 8.867 | 490 | 4.5e-04 | 21.2 |
| 01-01 18:23 | 3x3 | 8.862 | 510 | 4.5e-04 | 21.1 |
| 01-01 18:18 | 3x3 | 8.872 | 503 | 4.5e-04 | 21.1 |
| 01-01 18:13 | 3x3 | 8.889 | 509 | 4.5e-04 | 21.1 |
| 01-01 18:08 | 3x3 | 8.848 | 442 | 4.5e-04 | 21.1 |
| 01-01 18:03 | 3x3 | 8.890 | 500 | 4.5e-04 | 21.1 |
| 01-01 17:58 | 3x3 | 8.873 | 508 | 4.6e-04 | 21.1 |
| 01-01 17:36 | 3x3 | 8.901 | 210 | 4.6e-04 | 21.0 |
| 01-01 17:31 | 3x3 | 8.863 | 204 | 4.6e-04 | 21.0 |
| 01-01 17:26 | 3x3 | 8.877 | 210 | 4.6e-04 | 21.0 |
| 01-01 17:21 | 3x3 | 8.866 | 211 | 4.6e-04 | 21.0 |
