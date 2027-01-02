# Cube learner progress: variant `optimal3-moves`

Updated 2027-01-02 10:32 UTC · run 4 · 409,960 training steps · 14.2 h of training

**3x3 only: one look scores all 12 moves.** It learns from `optimal3`, which keeps training separately. Moves are quarter turns of the outer faces (a half turn counts as 2).

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search; `optimal3` makes the final choice)

| When (UTC) | Best cubes kept | Solved | Avg moves | Seconds per cube | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|
| 01-02 06:10 | 16,384 | 100/100 | 22.22 | 2.7 | 1.56 | 34% |
| 01-02 05:36 | 16,384 | 100/100 | 22.30 | 2.9 | 1.64 | 35% |
| 01-02 00:10 | 16,384 | 100/100 | 22.32 | 3.0 | 1.66 | 32% |

## Training log (latest first)

Agreement: how closely the 12 scores follow `optimal3`'s (1 = exactly). Cost: how many moves worse its favourite move is, by `optimal3`'s scores.

| When (UTC) | Size | Loss | Agreement | Cost | Steps/min | Learning rate |
|---|---|---|---|---|---|---|
| 01-02 10:27 | 3x3 | 0.471 | 0.821 | 0.34 | 484 | 9.5e-04 |
| 01-02 10:22 | 3x3 | 0.472 | 0.822 | 0.33 | 465 | 9.5e-04 |
| 01-02 10:17 | 3x3 | 0.471 | 0.821 | 0.34 | 472 | 9.5e-04 |
| 01-02 10:12 | 3x3 | 0.472 | 0.822 | 0.33 | 458 | 9.5e-04 |
| 01-02 10:07 | 3x3 | 0.472 | 0.822 | 0.33 | 467 | 9.5e-04 |
| 01-02 10:02 | 3x3 | 0.472 | 0.822 | 0.33 | 451 | 9.5e-04 |
| 01-02 09:57 | 3x3 | 0.472 | 0.822 | 0.33 | 459 | 9.5e-04 |
| 01-02 09:52 | 3x3 | 0.472 | 0.822 | 0.33 | 459 | 9.5e-04 |
| 01-02 09:47 | 3x3 | 0.472 | 0.821 | 0.33 | 462 | 9.5e-04 |
| 01-02 09:42 | 3x3 | 0.472 | 0.821 | 0.33 | 442 | 9.5e-04 |
| 01-02 09:37 | 3x3 | 0.473 | 0.821 | 0.33 | 452 | 9.5e-04 |
| 01-02 09:32 | 3x3 | 0.473 | 0.821 | 0.34 | 453 | 9.5e-04 |
| 01-02 09:27 | 3x3 | 0.473 | 0.819 | 0.34 | 470 | 9.6e-04 |
| 01-02 09:22 | 3x3 | 0.473 | 0.821 | 0.33 | 461 | 9.6e-04 |
| 01-02 09:17 | 3x3 | 0.474 | 0.820 | 0.34 | 464 | 9.6e-04 |
