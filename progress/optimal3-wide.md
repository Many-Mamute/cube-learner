# Cube learner progress: variant `optimal3-wide`

Updated 2027-01-01 19:53 UTC · run 15 · 604,360 training steps · 1,571 million examples · 53.3 h of training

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
| 01-01 19:48 | 3x3 | 8.852 | 509 | 4.3e-04 | 21.1 |
| 01-01 19:43 | 3x3 | 8.858 | 496 | 4.3e-04 | 21.1 |
| 01-01 19:38 | 3x3 | 8.850 | 503 | 4.3e-04 | 21.1 |
| 01-01 19:33 | 3x3 | 8.859 | 501 | 4.3e-04 | 21.1 |
| 01-01 19:28 | 3x3 | 8.867 | 498 | 4.3e-04 | 21.1 |
| 01-01 19:23 | 3x3 | 8.849 | 490 | 4.3e-04 | 21.1 |
| 01-01 19:18 | 3x3 | 8.851 | 483 | 4.3e-04 | 21.1 |
| 01-01 19:13 | 3x3 | 8.860 | 466 | 4.4e-04 | 21.1 |
| 01-01 19:08 | 3x3 | 8.855 | 500 | 4.4e-04 | 21.1 |
| 01-01 19:03 | 3x3 | 8.869 | 491 | 4.4e-04 | 21.1 |
| 01-01 18:58 | 3x3 | 8.871 | 506 | 4.4e-04 | 21.1 |
| 01-01 18:53 | 3x3 | 8.874 | 502 | 4.4e-04 | 21.1 |
| 01-01 18:48 | 3x3 | 8.862 | 508 | 4.4e-04 | 21.0 |
| 01-01 18:43 | 3x3 | 8.867 | 496 | 4.4e-04 | 21.1 |
| 01-01 18:38 | 3x3 | 8.880 | 500 | 4.5e-04 | 21.1 |
