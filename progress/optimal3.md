# Cube learner progress: variant `optimal3`

Updated 2026-12-31 16:29 UTC · run 8 · 1,002,460 training steps · 2,606 million examples · 27.6 h of training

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
| 12-31 16:25 | 3x3 | 9.090 | 503 | 8.1e-04 | 20.9 |
| 12-31 16:20 | 3x3 | 9.088 | 499 | 8.2e-04 | 20.9 |
| 12-31 16:14 | 3x3 | 9.113 | 505 | 8.2e-04 | 20.9 |
| 12-31 16:09 | 3x3 | 9.104 | 499 | 8.2e-04 | 20.9 |
| 12-31 16:04 | 3x3 | 9.086 | 504 | 8.2e-04 | 20.9 |
| 12-31 15:59 | 3x3 | 9.098 | 489 | 8.2e-04 | 20.9 |
| 12-31 15:54 | 3x3 | 9.072 | 502 | 8.2e-04 | 20.9 |
| 12-31 15:49 | 3x3 | 9.095 | 500 | 8.2e-04 | 20.9 |
| 12-31 15:44 | 3x3 | 9.104 | 507 | 8.2e-04 | 20.9 |
| 12-31 15:39 | 3x3 | 9.094 | 501 | 8.2e-04 | 20.9 |
| 12-31 15:34 | 3x3 | 9.100 | 504 | 8.3e-04 | 20.9 |
| 12-31 15:29 | 3x3 | 9.095 | 499 | 8.3e-04 | 20.9 |
| 12-31 15:24 | 3x3 | 9.086 | 507 | 8.3e-04 | 20.9 |
| 12-31 15:19 | 3x3 | 9.090 | 501 | 8.3e-04 | 20.9 |
| 12-31 15:14 | 3x3 | 9.097 | 503 | 8.3e-04 | 20.9 |
