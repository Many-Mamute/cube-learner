# Cube learner progress: variant `optimal3-moves`

Updated 2027-01-02 07:11 UTC · run 4 · 317,780 training steps · 10.9 h of training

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
| 01-02 07:06 | 3x3 | 0.480 | 0.818 | 0.34 | 453 | 9.7e-04 |
| 01-02 07:01 | 3x3 | 0.480 | 0.818 | 0.34 | 452 | 9.7e-04 |
| 01-02 06:56 | 3x3 | 0.481 | 0.817 | 0.34 | 454 | 9.7e-04 |
| 01-02 06:51 | 3x3 | 0.481 | 0.817 | 0.34 | 458 | 9.7e-04 |
| 01-02 06:46 | 3x3 | 0.482 | 0.818 | 0.35 | 455 | 9.7e-04 |
| 01-02 06:41 | 3x3 | 0.482 | 0.817 | 0.34 | 451 | 9.7e-04 |
| 01-02 06:36 | 3x3 | 0.483 | 0.816 | 0.34 | 456 | 9.7e-04 |
| 01-02 06:31 | 3x3 | 0.484 | 0.816 | 0.35 | 450 | 9.7e-04 |
| 01-02 06:26 | 3x3 | 0.484 | 0.815 | 0.35 | 403 | 9.7e-04 |
| 01-02 06:21 | 3x3 | 0.483 | 0.816 | 0.35 | 470 | 9.7e-04 |
| 01-02 06:16 | 3x3 | 0.471 | 0.814 | 0.35 | 459 | 9.7e-04 |
| 01-02 06:02 | 3x3 | 0.487 | 0.815 | 0.35 | 547 | 9.8e-04 |
| 01-02 05:57 | 3x3 | 0.488 | 0.814 | 0.35 | 521 | 9.8e-04 |
| 01-02 05:51 | 3x3 | 0.489 | 0.815 | 0.35 | 490 | 9.8e-04 |
| 01-02 05:46 | 3x3 | 0.488 | 0.814 | 0.35 | 543 | 9.8e-04 |
