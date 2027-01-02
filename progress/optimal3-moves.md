# Cube learner progress: variant `optimal3-moves`

Updated 2027-01-02 02:31 UTC · run 2 · 185,560 training steps · 6.4 h of training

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
| 01-02 02:27 | 3x3 | 0.500 | 0.811 | 0.35 | 506 | 9.9e-04 |
| 01-02 02:22 | 3x3 | 0.500 | 0.811 | 0.36 | 502 | 9.9e-04 |
| 01-02 02:17 | 3x3 | 0.501 | 0.811 | 0.35 | 504 | 9.9e-04 |
| 01-02 02:12 | 3x3 | 0.502 | 0.811 | 0.36 | 502 | 9.9e-04 |
| 01-02 02:07 | 3x3 | 0.502 | 0.810 | 0.35 | 506 | 9.9e-04 |
| 01-02 02:01 | 3x3 | 0.503 | 0.810 | 0.35 | 502 | 9.9e-04 |
| 01-02 01:56 | 3x3 | 0.503 | 0.809 | 0.36 | 506 | 9.9e-04 |
| 01-02 01:51 | 3x3 | 0.504 | 0.810 | 0.36 | 502 | 9.9e-04 |
| 01-02 01:46 | 3x3 | 0.505 | 0.809 | 0.36 | 505 | 9.9e-04 |
| 01-02 01:41 | 3x3 | 0.505 | 0.809 | 0.36 | 495 | 9.9e-04 |
| 01-02 01:36 | 3x3 | 0.506 | 0.806 | 0.37 | 506 | 9.9e-04 |
| 01-02 01:31 | 3x3 | 0.507 | 0.807 | 0.36 | 499 | 9.9e-04 |
| 01-02 01:26 | 3x3 | 0.508 | 0.807 | 0.37 | 505 | 9.9e-04 |
| 01-02 01:21 | 3x3 | 0.508 | 0.806 | 0.37 | 494 | 9.9e-04 |
| 01-02 01:16 | 3x3 | 0.509 | 0.808 | 0.36 | 504 | 9.9e-04 |
