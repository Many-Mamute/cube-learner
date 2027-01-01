# Cube learner progress: variant `optimal3-moves`

Updated 2027-01-01 22:43 UTC · run 1 · 76,120 training steps · 2.7 h of training

**3x3 only: one look scores all 12 moves.** It learns from `optimal3`, which keeps training separately. Moves are quarter turns of the outer faces (a half turn counts as 2).

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search; `optimal3` makes the final choice)

| When (UTC) | Best cubes kept | Solved | Avg moves | Seconds per cube | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|

## Training log (latest first)

Agreement: how closely the 12 scores follow `optimal3`'s (1 = exactly). Cost: how many moves worse its favourite move is, by `optimal3`'s scores.

| When (UTC) | Size | Loss | Agreement | Cost | Steps/min | Learning rate |
|---|---|---|---|---|---|---|
| 01-01 22:38 | 3x3 | 0.533 | 0.795 | 0.38 | 480 | 1.0e-03 |
| 01-01 22:33 | 3x3 | 0.536 | 0.795 | 0.38 | 475 | 1.0e-03 |
| 01-01 22:28 | 3x3 | 0.538 | 0.793 | 0.39 | 485 | 1.0e-03 |
| 01-01 22:23 | 3x3 | 0.540 | 0.792 | 0.39 | 485 | 1.0e-03 |
| 01-01 22:18 | 3x3 | 0.543 | 0.790 | 0.39 | 483 | 1.0e-03 |
| 01-01 22:13 | 3x3 | 0.546 | 0.790 | 0.40 | 467 | 1.0e-03 |
| 01-01 22:08 | 3x3 | 0.549 | 0.788 | 0.40 | 485 | 1.0e-03 |
| 01-01 22:03 | 3x3 | 0.552 | 0.788 | 0.40 | 475 | 1.0e-03 |
| 01-01 21:58 | 3x3 | 0.556 | 0.787 | 0.40 | 486 | 1.0e-03 |
| 01-01 21:53 | 3x3 | 0.560 | 0.785 | 0.41 | 480 | 1.0e-03 |
| 01-01 21:48 | 3x3 | 0.564 | 0.781 | 0.41 | 481 | 1.0e-03 |
| 01-01 21:43 | 3x3 | 0.569 | 0.781 | 0.42 | 469 | 1.0e-03 |
| 01-01 21:38 | 3x3 | 0.573 | 0.778 | 0.42 | 478 | 1.0e-03 |
| 01-01 21:33 | 3x3 | 0.578 | 0.777 | 0.42 | 475 | 1.0e-03 |
| 01-01 21:28 | 3x3 | 0.583 | 0.775 | 0.43 | 482 | 1.0e-03 |
