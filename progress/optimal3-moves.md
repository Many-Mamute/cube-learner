# Cube learner progress: variant `optimal3-moves`

Updated 2027-01-02 03:31 UTC · run 2 · 215,680 training steps · 7.4 h of training

**3x3 only: one look scores all 12 moves.** It learns from `optimal3`, which keeps training separately. Moves are quarter turns of the outer faces (a half turn counts as 2).

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search; `optimal3` makes the final choice)

| When (UTC) | Best cubes kept | Solved | Avg moves | Seconds per cube | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 01-02 00:10 | 16,384 | 100/100 | 22.32 | 3.0 | 1.66 | 32% |

## Training log (latest first)

Agreement: how closely the 12 scores follow `optimal3`'s (1 = exactly). Cost: how many moves worse its favourite move is, by `optimal3`'s scores.

| When (UTC) | Size | Loss | Agreement | Cost | Steps/min | Learning rate |
|---|---|---|---|---|---|---|
| 01-02 03:27 | 3x3 | 0.494 | 0.812 | 0.35 | 506 | 9.9e-04 |
| 01-02 03:22 | 3x3 | 0.494 | 0.813 | 0.35 | 503 | 9.9e-04 |
| 01-02 03:17 | 3x3 | 0.495 | 0.814 | 0.35 | 501 | 9.9e-04 |
| 01-02 03:12 | 3x3 | 0.495 | 0.812 | 0.35 | 502 | 9.9e-04 |
| 01-02 03:07 | 3x3 | 0.496 | 0.812 | 0.35 | 505 | 9.9e-04 |
| 01-02 03:02 | 3x3 | 0.496 | 0.813 | 0.35 | 503 | 9.9e-04 |
| 01-02 02:57 | 3x3 | 0.497 | 0.811 | 0.35 | 506 | 9.9e-04 |
| 01-02 02:52 | 3x3 | 0.497 | 0.812 | 0.36 | 483 | 9.9e-04 |
| 01-02 02:47 | 3x3 | 0.498 | 0.812 | 0.36 | 505 | 9.9e-04 |
| 01-02 02:42 | 3x3 | 0.498 | 0.812 | 0.35 | 499 | 9.9e-04 |
| 01-02 02:37 | 3x3 | 0.499 | 0.812 | 0.35 | 506 | 9.9e-04 |
| 01-02 02:32 | 3x3 | 0.500 | 0.810 | 0.36 | 495 | 9.9e-04 |
| 01-02 02:27 | 3x3 | 0.500 | 0.811 | 0.35 | 506 | 9.9e-04 |
| 01-02 02:22 | 3x3 | 0.500 | 0.811 | 0.36 | 502 | 9.9e-04 |
| 01-02 02:17 | 3x3 | 0.501 | 0.811 | 0.35 | 504 | 9.9e-04 |
