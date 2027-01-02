# Cube learner progress: variant `optimal3-moves`

Updated 2027-01-02 13:01 UTC · run 6 · 474,840 training steps · 16.5 h of training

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
| 01-02 12:56 | 3x3 | 0.473 | 0.822 | 0.33 | 472 | 9.3e-04 |
| 01-02 12:51 | 3x3 | 0.474 | 0.821 | 0.33 | 472 | 9.3e-04 |
| 01-02 12:46 | 3x3 | 0.474 | 0.822 | 0.33 | 471 | 9.3e-04 |
| 01-02 12:41 | 3x3 | 0.474 | 0.823 | 0.33 | 475 | 9.3e-04 |
| 01-02 12:36 | 3x3 | 0.475 | 0.822 | 0.34 | 465 | 9.3e-04 |
| 01-02 12:31 | 3x3 | 0.475 | 0.822 | 0.33 | 482 | 9.3e-04 |
| 01-02 12:26 | 3x3 | 0.475 | 0.821 | 0.33 | 420 | 9.4e-04 |
| 01-02 12:21 | 3x3 | 0.473 | 0.822 | 0.33 | 481 | 9.4e-04 |
| 01-02 12:16 | 3x3 | 0.462 | 0.821 | 0.33 | 479 | 9.4e-04 |
| 01-02 12:03 | 3x3 | 0.475 | 0.822 | 0.33 | 479 | 9.4e-04 |
| 01-02 11:58 | 3x3 | 0.476 | 0.821 | 0.33 | 487 | 9.4e-04 |
| 01-02 11:53 | 3x3 | 0.477 | 0.821 | 0.33 | 491 | 9.4e-04 |
| 01-02 11:48 | 3x3 | 0.475 | 0.821 | 0.34 | 441 | 9.4e-04 |
| 01-02 11:42 | 3x3 | 0.465 | 0.818 | 0.34 | 485 | 9.4e-04 |
| 01-02 11:28 | 3x3 | 0.470 | 0.822 | 0.33 | 474 | 9.4e-04 |
