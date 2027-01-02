# Cube learner progress: variant `optimal3-moves`

Updated 2027-01-02 14:42 UTC · run 6 · 522,400 training steps · 18.2 h of training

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
| 01-02 14:37 | 3x3 | 0.470 | 0.823 | 0.33 | 482 | 9.2e-04 |
| 01-02 14:32 | 3x3 | 0.471 | 0.823 | 0.33 | 479 | 9.2e-04 |
| 01-02 14:27 | 3x3 | 0.471 | 0.823 | 0.34 | 476 | 9.2e-04 |
| 01-02 14:22 | 3x3 | 0.470 | 0.823 | 0.33 | 465 | 9.2e-04 |
| 01-02 14:17 | 3x3 | 0.470 | 0.824 | 0.33 | 484 | 9.2e-04 |
| 01-02 14:12 | 3x3 | 0.471 | 0.823 | 0.33 | 476 | 9.2e-04 |
| 01-02 14:07 | 3x3 | 0.471 | 0.822 | 0.33 | 478 | 9.2e-04 |
| 01-02 14:02 | 3x3 | 0.472 | 0.823 | 0.33 | 476 | 9.2e-04 |
| 01-02 13:57 | 3x3 | 0.472 | 0.824 | 0.33 | 482 | 9.2e-04 |
| 01-02 13:52 | 3x3 | 0.472 | 0.823 | 0.33 | 470 | 9.2e-04 |
| 01-02 13:47 | 3x3 | 0.472 | 0.823 | 0.33 | 465 | 9.2e-04 |
| 01-02 13:42 | 3x3 | 0.471 | 0.823 | 0.33 | 462 | 9.2e-04 |
| 01-02 13:37 | 3x3 | 0.471 | 0.823 | 0.33 | 478 | 9.3e-04 |
| 01-02 13:32 | 3x3 | 0.472 | 0.823 | 0.33 | 470 | 9.3e-04 |
| 01-02 13:27 | 3x3 | 0.472 | 0.823 | 0.33 | 482 | 9.3e-04 |
