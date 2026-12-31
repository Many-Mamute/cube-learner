# Cube learner progress: variant `optimal3`

Updated 2026-12-31 13:18 UTC · run 8 · 907,270 training steps · 2,359 million examples · 24.4 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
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
| 12-31 13:14 | 3x3 | 9.122 | 504 | 8.5e-04 | 20.9 |
| 12-31 13:09 | 3x3 | 9.113 | 497 | 8.5e-04 | 20.9 |
| 12-31 13:04 | 3x3 | 9.122 | 503 | 8.5e-04 | 20.9 |
| 12-31 12:59 | 3x3 | 9.087 | 500 | 8.6e-04 | 20.9 |
| 12-31 12:54 | 3x3 | 9.097 | 502 | 8.6e-04 | 20.9 |
| 12-31 12:49 | 3x3 | 9.122 | 503 | 8.6e-04 | 20.9 |
| 12-31 12:44 | 3x3 | 9.093 | 501 | 8.6e-04 | 20.9 |
| 12-31 12:39 | 3x3 | 9.129 | 490 | 8.6e-04 | 20.9 |
| 12-31 12:34 | 3x3 | 9.099 | 503 | 8.6e-04 | 20.9 |
| 12-31 12:29 | 3x3 | 9.102 | 450 | 8.6e-04 | 20.9 |
| 12-31 12:23 | 3x3 | 9.104 | 494 | 8.6e-04 | 20.9 |
| 12-31 12:05 | 3x3 | 9.106 | 944 | 8.6e-04 | 21.0 |
| 12-31 12:00 | 3x3 | 9.121 | 955 | 8.6e-04 | 21.0 |
| 12-31 11:55 | 3x3 | 9.121 | 943 | 8.7e-04 | 21.0 |
| 12-31 11:50 | 3x3 | 9.110 | 964 | 8.7e-04 | 21.0 |
