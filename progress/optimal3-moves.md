# Cube learner progress: variant `optimal3-moves`

Updated 2027-01-02 04:41 UTC · run 2 · 250,680 training steps · 8.6 h of training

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
| 01-02 04:37 | 3x3 | 0.487 | 0.817 | 0.35 | 503 | 9.8e-04 |
| 01-02 04:32 | 3x3 | 0.488 | 0.817 | 0.35 | 484 | 9.8e-04 |
| 01-02 04:27 | 3x3 | 0.489 | 0.817 | 0.35 | 501 | 9.8e-04 |
| 01-02 04:22 | 3x3 | 0.488 | 0.815 | 0.35 | 500 | 9.8e-04 |
| 01-02 04:17 | 3x3 | 0.489 | 0.816 | 0.35 | 504 | 9.8e-04 |
| 01-02 04:12 | 3x3 | 0.490 | 0.815 | 0.35 | 502 | 9.8e-04 |
| 01-02 04:07 | 3x3 | 0.491 | 0.816 | 0.35 | 506 | 9.8e-04 |
| 01-02 04:02 | 3x3 | 0.491 | 0.815 | 0.35 | 481 | 9.8e-04 |
| 01-02 03:57 | 3x3 | 0.491 | 0.815 | 0.35 | 506 | 9.8e-04 |
| 01-02 03:52 | 3x3 | 0.491 | 0.815 | 0.35 | 500 | 9.8e-04 |
| 01-02 03:47 | 3x3 | 0.492 | 0.814 | 0.35 | 506 | 9.8e-04 |
| 01-02 03:42 | 3x3 | 0.493 | 0.814 | 0.35 | 502 | 9.9e-04 |
| 01-02 03:37 | 3x3 | 0.493 | 0.815 | 0.35 | 506 | 9.9e-04 |
| 01-02 03:32 | 3x3 | 0.494 | 0.814 | 0.35 | 493 | 9.9e-04 |
| 01-02 03:27 | 3x3 | 0.494 | 0.812 | 0.35 | 506 | 9.9e-04 |
