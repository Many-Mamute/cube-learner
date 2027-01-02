# Cube learner progress: variant `optimal3-moves`

Updated 2027-01-02 09:01 UTC · run 4 · 368,260 training steps · 12.7 h of training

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
| 01-02 08:57 | 3x3 | 0.475 | 0.820 | 0.34 | 459 | 9.6e-04 |
| 01-02 08:52 | 3x3 | 0.475 | 0.820 | 0.33 | 464 | 9.6e-04 |
| 01-02 08:47 | 3x3 | 0.475 | 0.820 | 0.33 | 472 | 9.6e-04 |
| 01-02 08:42 | 3x3 | 0.475 | 0.820 | 0.33 | 460 | 9.6e-04 |
| 01-02 08:37 | 3x3 | 0.476 | 0.820 | 0.34 | 471 | 9.6e-04 |
| 01-02 08:32 | 3x3 | 0.476 | 0.819 | 0.33 | 439 | 9.6e-04 |
| 01-02 08:27 | 3x3 | 0.476 | 0.819 | 0.33 | 465 | 9.6e-04 |
| 01-02 08:22 | 3x3 | 0.476 | 0.818 | 0.34 | 449 | 9.6e-04 |
| 01-02 08:17 | 3x3 | 0.477 | 0.819 | 0.34 | 452 | 9.6e-04 |
| 01-02 08:12 | 3x3 | 0.477 | 0.819 | 0.34 | 450 | 9.6e-04 |
| 01-02 08:07 | 3x3 | 0.477 | 0.819 | 0.34 | 457 | 9.6e-04 |
| 01-02 08:02 | 3x3 | 0.476 | 0.818 | 0.34 | 453 | 9.6e-04 |
| 01-02 07:57 | 3x3 | 0.477 | 0.819 | 0.35 | 460 | 9.6e-04 |
| 01-02 07:52 | 3x3 | 0.477 | 0.820 | 0.34 | 454 | 9.7e-04 |
| 01-02 07:47 | 3x3 | 0.478 | 0.818 | 0.34 | 457 | 9.7e-04 |
