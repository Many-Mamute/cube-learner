# Cube learner progress: variant `optimal3-moves`

Updated 2027-01-01 23:13 UTC · run 1 · 90,480 training steps · 3.2 h of training

**3x3 only: one look scores all 12 moves.** It learns from `optimal3`, which keeps training separately. Moves are quarter turns of the outer faces (a half turn counts as 2).

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search; `optimal3` makes the final choice)

| When (UTC) | Best cubes kept | Solved | Avg moves | Seconds per cube | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|

## Training log (latest first)

Agreement: how closely the 12 scores follow `optimal3`'s (1 = exactly). Cost: how many moves worse its favourite move is, by `optimal3`'s scores.

| When (UTC) | Size | Loss | Agreement | Cost | Steps/min | Learning rate |
|---|---|---|---|---|---|---|
| 01-01 23:08 | 3x3 | 0.522 | 0.799 | 0.37 | 488 | 1.0e-03 |
| 01-01 23:03 | 3x3 | 0.524 | 0.800 | 0.37 | 476 | 1.0e-03 |
| 01-01 22:58 | 3x3 | 0.526 | 0.797 | 0.38 | 477 | 1.0e-03 |
| 01-01 22:53 | 3x3 | 0.527 | 0.798 | 0.38 | 477 | 1.0e-03 |
| 01-01 22:48 | 3x3 | 0.530 | 0.796 | 0.38 | 480 | 1.0e-03 |
| 01-01 22:43 | 3x3 | 0.531 | 0.797 | 0.38 | 467 | 1.0e-03 |
| 01-01 22:38 | 3x3 | 0.533 | 0.795 | 0.38 | 480 | 1.0e-03 |
| 01-01 22:33 | 3x3 | 0.536 | 0.795 | 0.38 | 475 | 1.0e-03 |
| 01-01 22:28 | 3x3 | 0.538 | 0.793 | 0.39 | 485 | 1.0e-03 |
| 01-01 22:23 | 3x3 | 0.540 | 0.792 | 0.39 | 485 | 1.0e-03 |
| 01-01 22:18 | 3x3 | 0.543 | 0.790 | 0.39 | 483 | 1.0e-03 |
| 01-01 22:13 | 3x3 | 0.546 | 0.790 | 0.40 | 467 | 1.0e-03 |
| 01-01 22:08 | 3x3 | 0.549 | 0.788 | 0.40 | 485 | 1.0e-03 |
| 01-01 22:03 | 3x3 | 0.552 | 0.788 | 0.40 | 475 | 1.0e-03 |
| 01-01 21:58 | 3x3 | 0.556 | 0.787 | 0.40 | 486 | 1.0e-03 |
