# Cube learner progress: variant `optimal3`

Updated 2026-12-31 12:38 UTC · run 8 · 887,250 training steps · 2,307 million examples · 23.7 h of training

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
| 12-31 12:34 | 3x3 | 9.099 | 503 | 8.6e-04 | 20.9 |
| 12-31 12:29 | 3x3 | 9.102 | 450 | 8.6e-04 | 20.9 |
| 12-31 12:23 | 3x3 | 9.104 | 494 | 8.6e-04 | 20.9 |
| 12-31 12:05 | 3x3 | 9.106 | 944 | 8.6e-04 | 21.0 |
| 12-31 12:00 | 3x3 | 9.121 | 955 | 8.6e-04 | 21.0 |
| 12-31 11:55 | 3x3 | 9.121 | 943 | 8.7e-04 | 21.0 |
| 12-31 11:50 | 3x3 | 9.110 | 964 | 8.7e-04 | 21.0 |
| 12-31 11:45 | 3x3 | 9.107 | 945 | 8.7e-04 | 21.0 |
| 12-31 11:40 | 3x3 | 9.123 | 955 | 8.7e-04 | 21.0 |
| 12-31 11:35 | 3x3 | 9.136 | 886 | 8.7e-04 | 21.0 |
| 12-31 11:29 | 3x3 | 9.104 | 933 | 8.7e-04 | 21.0 |
| 12-31 11:07 | 3x3 | 9.126 | 646 | 8.7e-04 | 21.0 |
| 12-31 11:02 | 3x3 | 9.109 | 631 | 8.7e-04 | 21.0 |
| 12-31 10:57 | 3x3 | 9.132 | 645 | 8.7e-04 | 21.0 |
| 12-31 10:52 | 3x3 | 9.122 | 626 | 8.7e-04 | 21.0 |
