# Cube learner progress: variant `optimal3-moves`

Updated 2027-01-01 21:52 UTC · run 1 · 52,100 training steps · 1.8 h of training

**3x3 only: one look scores all 12 moves.** It learns from `optimal3`, which keeps training separately. Moves are quarter turns of the outer faces (a half turn counts as 2).

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search; `optimal3` makes the final choice)

| When (UTC) | Best cubes kept | Solved | Avg moves | Seconds per cube | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|

## Training log (latest first)

Agreement: how closely the 12 scores follow `optimal3`'s (1 = exactly). Cost: how many moves worse its favourite move is, by `optimal3`'s scores.

| When (UTC) | Size | Loss | Agreement | Cost | Steps/min | Learning rate |
|---|---|---|---|---|---|---|
| 01-01 21:48 | 3x3 | 0.564 | 0.781 | 0.41 | 481 | 1.0e-03 |
| 01-01 21:43 | 3x3 | 0.569 | 0.781 | 0.42 | 469 | 1.0e-03 |
| 01-01 21:38 | 3x3 | 0.573 | 0.778 | 0.42 | 478 | 1.0e-03 |
| 01-01 21:33 | 3x3 | 0.578 | 0.777 | 0.42 | 475 | 1.0e-03 |
| 01-01 21:28 | 3x3 | 0.583 | 0.775 | 0.43 | 482 | 1.0e-03 |
| 01-01 21:23 | 3x3 | 0.590 | 0.770 | 0.44 | 472 | 1.0e-03 |
| 01-01 21:18 | 3x3 | 0.596 | 0.769 | 0.44 | 475 | 1.0e-03 |
| 01-01 21:13 | 3x3 | 0.601 | 0.766 | 0.44 | 469 | 1.0e-03 |
| 01-01 21:08 | 3x3 | 0.608 | 0.762 | 0.46 | 474 | 1.0e-03 |
| 01-01 21:03 | 3x3 | 0.617 | 0.758 | 0.46 | 469 | 1.0e-03 |
| 01-01 20:58 | 3x3 | 0.625 | 0.755 | 0.47 | 476 | 1.0e-03 |
| 01-01 20:53 | 3x3 | 0.634 | 0.750 | 0.48 | 467 | 1.0e-03 |
| 01-01 20:48 | 3x3 | 0.645 | 0.747 | 0.49 | 479 | 1.0e-03 |
| 01-01 20:43 | 3x3 | 0.657 | 0.740 | 0.50 | 473 | 1.0e-03 |
| 01-01 20:38 | 3x3 | 0.670 | 0.735 | 0.51 | 478 | 1.0e-03 |
