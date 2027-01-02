# Cube learner progress: variant `optimal3-moves`

Updated 2027-01-02 16:22 UTC · run 6 · 569,940 training steps · 19.8 h of training

**3x3 only: one look scores all 12 moves.** It learns from `optimal3`, which keeps training separately. Moves are quarter turns of the outer faces (a half turn counts as 2).

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search; `optimal3` makes the final choice)

| When (UTC) | Best cubes kept | Solved | Avg moves | Seconds per cube | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 01-02 12:10 | 16,384 | 100/100 | 22.20 | 3.0 | 1.54 | 37% |
| 01-02 11:36 | 16,384 | 100/100 | 22.24 | 3.2 | 1.58 | 37% |
| 01-02 06:10 | 16,384 | 100/100 | 22.22 | 2.7 | 1.56 | 34% |
| 01-02 05:36 | 16,384 | 100/100 | 22.30 | 2.9 | 1.64 | 35% |
| 01-02 00:10 | 16,384 | 100/100 | 22.32 | 3.0 | 1.66 | 32% |

## Training log (latest first)

Agreement: how closely the 12 scores follow `optimal3`'s (1 = exactly). Cost: how many moves worse its favourite move is, by `optimal3`'s scores.

| When (UTC) | Size | Loss | Agreement | Cost | Steps/min | Learning rate |
|---|---|---|---|---|---|---|
| 01-02 16:17 | 3x3 | 0.468 | 0.825 | 0.33 | 482 | 9.0e-04 |
| 01-02 16:12 | 3x3 | 0.468 | 0.824 | 0.33 | 474 | 9.0e-04 |
| 01-02 16:07 | 3x3 | 0.469 | 0.824 | 0.33 | 481 | 9.0e-04 |
| 01-02 16:02 | 3x3 | 0.468 | 0.825 | 0.33 | 472 | 9.0e-04 |
| 01-02 15:57 | 3x3 | 0.468 | 0.825 | 0.33 | 473 | 9.0e-04 |
| 01-02 15:52 | 3x3 | 0.469 | 0.825 | 0.32 | 459 | 9.1e-04 |
| 01-02 15:47 | 3x3 | 0.469 | 0.824 | 0.33 | 477 | 9.1e-04 |
| 01-02 15:42 | 3x3 | 0.468 | 0.824 | 0.33 | 465 | 9.1e-04 |
| 01-02 15:37 | 3x3 | 0.469 | 0.824 | 0.33 | 477 | 9.1e-04 |
| 01-02 15:32 | 3x3 | 0.469 | 0.824 | 0.33 | 476 | 9.1e-04 |
| 01-02 15:27 | 3x3 | 0.469 | 0.824 | 0.33 | 485 | 9.1e-04 |
| 01-02 15:22 | 3x3 | 0.469 | 0.824 | 0.33 | 468 | 9.1e-04 |
| 01-02 15:17 | 3x3 | 0.470 | 0.824 | 0.33 | 478 | 9.1e-04 |
| 01-02 15:12 | 3x3 | 0.470 | 0.823 | 0.33 | 459 | 9.1e-04 |
| 01-02 15:07 | 3x3 | 0.469 | 0.824 | 0.33 | 471 | 9.1e-04 |
