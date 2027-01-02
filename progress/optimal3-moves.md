# Cube learner progress: variant `optimal3-moves`

Updated 2027-01-02 01:31 UTC · run 2 · 155,360 training steps · 5.4 h of training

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
| 01-02 01:26 | 3x3 | 0.508 | 0.807 | 0.37 | 505 | 9.9e-04 |
| 01-02 01:21 | 3x3 | 0.508 | 0.806 | 0.37 | 494 | 9.9e-04 |
| 01-02 01:16 | 3x3 | 0.509 | 0.808 | 0.36 | 504 | 9.9e-04 |
| 01-02 01:11 | 3x3 | 0.509 | 0.807 | 0.36 | 502 | 9.9e-04 |
| 01-02 01:06 | 3x3 | 0.511 | 0.806 | 0.36 | 504 | 9.9e-04 |
| 01-02 01:01 | 3x3 | 0.512 | 0.805 | 0.37 | 496 | 9.9e-04 |
| 01-02 00:56 | 3x3 | 0.513 | 0.804 | 0.37 | 505 | 9.9e-04 |
| 01-02 00:51 | 3x3 | 0.513 | 0.805 | 0.37 | 503 | 9.9e-04 |
| 01-02 00:46 | 3x3 | 0.514 | 0.804 | 0.37 | 505 | 9.9e-04 |
| 01-02 00:41 | 3x3 | 0.515 | 0.804 | 0.37 | 501 | 9.9e-04 |
| 01-02 00:36 | 3x3 | 0.516 | 0.804 | 0.37 | 494 | 9.9e-04 |
| 01-02 00:31 | 3x3 | 0.518 | 0.803 | 0.37 | 505 | 9.9e-04 |
| 01-02 00:26 | 3x3 | 0.520 | 0.803 | 0.37 | 443 | 1.0e-03 |
| 01-02 00:21 | 3x3 | 0.519 | 0.802 | 0.38 | 503 | 1.0e-03 |
| 01-02 00:16 | 3x3 | 0.505 | 0.800 | 0.38 | 501 | 1.0e-03 |
