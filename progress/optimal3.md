# Cube learner progress: variant `optimal3`

Updated 2026-12-31 07:11 UTC · run 6 · 685,860 training steps · 1,783 million examples · 18.7 h of training

**3x3 only, aiming for optimal solutions.** Moves are quarter turns of the outer faces (a half turn counts as 2). There is no depth curriculum: every batch mixes walks of 1 to 26 moves, so the depth never changes.

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search)

| When (UTC) | Best cubes kept | Solved | Avg moves | Optimum proven for | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 12-31 05:50 | 8,192 | 25/25 | 23.28 | 21 | 2.56 | 20% |
| 12-31 00:17 | 8,192 | 30/30 | 23.33 | 0 | 2.80 | 7% |
| 12-30 23:24 | 8,192 | 25/25 | 23.36 | 0 | 2.88 | 12% |
| 12-30 17:51 | 8,192 | 40/40 | 23.02 | 0 | - | - |
| 12-30 12:17 | 8,192 | 48/48 | 23.62 | 0 | - | - |

## Training log (latest first)

The loss cannot reach 0: the same cube can come from walks of different lengths.

| When (UTC) | Size | Loss | Steps/min | Learning rate | Est. for a random cube |
|---|---|---|---|---|---|
| 12-31 07:07 | 3x3 | 9.168 | 645 | 9.1e-04 | 21.0 |
| 12-31 07:02 | 3x3 | 9.159 | 636 | 9.1e-04 | 21.0 |
| 12-31 06:57 | 3x3 | 9.168 | 643 | 9.1e-04 | 21.0 |
| 12-31 06:52 | 3x3 | 9.175 | 637 | 9.1e-04 | 21.0 |
| 12-31 06:47 | 3x3 | 9.167 | 646 | 9.1e-04 | 21.0 |
| 12-31 06:42 | 3x3 | 9.168 | 642 | 9.2e-04 | 21.0 |
| 12-31 06:37 | 3x3 | 9.186 | 644 | 9.2e-04 | 21.0 |
| 12-31 06:32 | 3x3 | 9.195 | 639 | 9.2e-04 | 21.0 |
| 12-31 06:27 | 3x3 | 9.187 | 642 | 9.2e-04 | 21.0 |
| 12-31 06:22 | 3x3 | 9.179 | 640 | 9.2e-04 | 21.0 |
| 12-31 06:17 | 3x3 | 9.180 | 646 | 9.2e-04 | 21.0 |
| 12-31 06:12 | 3x3 | 9.176 | 624 | 9.2e-04 | 21.0 |
| 12-31 06:07 | 3x3 | 9.161 | 642 | 9.2e-04 | 21.0 |
| 12-31 06:02 | 3x3 | 9.164 | 593 | 9.2e-04 | 21.0 |
| 12-31 05:56 | 3x3 | 9.184 | 641 | 9.2e-04 | 21.0 |
