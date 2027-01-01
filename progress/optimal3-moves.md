# Cube learner progress: variant `optimal3-moves`

Updated 2027-01-01 20:12 UTC · run 1 · 4,820 training steps · 0.2 h of training

**3x3 only: one look scores all 12 moves.** It learns from `optimal3`, which keeps training separately. Moves are quarter turns of the outer faces (a half turn counts as 2).

Goal before the 4x4: an average gap to optimal of 0.5 moves or less on all 100 test cubes.

## Tests on fully random cubes (beam search; `optimal3` makes the final choice)

| When (UTC) | Best cubes kept | Solved | Avg moves | Seconds per cube | Avg gap to optimal (at most) | Solved optimally (at least) |
|---|---|---|---|---|---|---|

## Training log (latest first)

Agreement: how closely the 12 scores follow `optimal3`'s (1 = exactly). Cost: how many moves worse its favourite move is, by `optimal3`'s scores.

| When (UTC) | Size | Loss | Agreement | Cost | Steps/min | Learning rate |
|---|---|---|---|---|---|---|
| 01-01 20:08 | 3x3 | 0.979 | 0.621 | 0.76 | 482 | 1.0e-03 |
| 01-01 20:03 | 3x3 | 1.262 | 0.259 | 1.63 | 479 | 1.0e-03 |
