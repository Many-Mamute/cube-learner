# Cube learner progress: variant `optimal3-moves`

Updated 2027-01-02 00:10 UTC · run 1 · 115,420 training steps · 4.0 h of training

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
| 01-02 00:04 | 3x3 | 0.509 | 0.805 | 0.37 | 479 | 1.0e-03 |
| 01-01 23:59 | 3x3 | 0.510 | 0.802 | 0.37 | 482 | 1.0e-03 |
| 01-01 23:54 | 3x3 | 0.511 | 0.805 | 0.36 | 475 | 1.0e-03 |
| 01-01 23:49 | 3x3 | 0.512 | 0.804 | 0.36 | 482 | 1.0e-03 |
| 01-01 23:44 | 3x3 | 0.514 | 0.804 | 0.36 | 458 | 1.0e-03 |
| 01-01 23:39 | 3x3 | 0.514 | 0.803 | 0.37 | 479 | 1.0e-03 |
| 01-01 23:34 | 3x3 | 0.516 | 0.801 | 0.37 | 471 | 1.0e-03 |
| 01-01 23:29 | 3x3 | 0.517 | 0.802 | 0.37 | 479 | 1.0e-03 |
| 01-01 23:24 | 3x3 | 0.519 | 0.803 | 0.37 | 481 | 1.0e-03 |
| 01-01 23:19 | 3x3 | 0.520 | 0.802 | 0.37 | 478 | 1.0e-03 |
| 01-01 23:13 | 3x3 | 0.521 | 0.801 | 0.37 | 463 | 1.0e-03 |
| 01-01 23:08 | 3x3 | 0.522 | 0.799 | 0.37 | 488 | 1.0e-03 |
| 01-01 23:03 | 3x3 | 0.524 | 0.800 | 0.37 | 476 | 1.0e-03 |
| 01-01 22:58 | 3x3 | 0.526 | 0.797 | 0.38 | 477 | 1.0e-03 |
| 01-01 22:53 | 3x3 | 0.527 | 0.798 | 0.38 | 477 | 1.0e-03 |
