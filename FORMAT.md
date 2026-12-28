# Using the trained network in another program

Everything needed to reuse what the network has learned, without this code.

## Files (one folder per variant, `checkpoint/<variant>/`)
- `weights.npz` - every weight as a plain numpy array, named as in `cube_learner/model.py`.
- `model_config.json` - network width, layers, heads, input and output description.
- `model.pt` - the same weights plus optimiser state, for resuming training.

## Input: one row of 18 numbers per piece
A cube of size N has every piece with at least one sticker (2x2: 8, 3x3: 26, 4x4: 56, 5x5: 98).
Coordinates run from -k to k in steps of 2, with k = N - 1; x = right, y = up, z = front.

| Numbers | Meaning |
|---|---|
| 0-2 | where the piece is now, divided by k |
| 3-5 | where it belongs on a solved cube, divided by k |
| 6-14 | its rotation from the solved cube, a 3x3 matrix, row by row |
| 15-17 | type: corner (3 stickers), edge (2), centre (1), one-hot |

The order of pieces does not matter. The network also takes N.

**Orientation convention:** before reading the pieces, turn the whole cube so the reference
piece is back where it belongs: the DBL corner (even N) or the U centre (odd N).

**Same-coloured centres:** if `model_config.json` has `"same_centres": true`, also rename same-coloured centres
with `Cube(n, same_centres=True).relabel_centres` first, and on odd N hold the cube by its middle U and F centres.

## Output
Estimated number of moves left, where a move is a quarter turn of any single layer (inner
slices included). Half turns count as 2.

## Moves and benchmarks
Moves are written SiGN-style: `R` = outer right layer clockwise (seen from the right),
`2R` = second layer from the right, `'` = anticlockwise; likewise `U`, `F`.
`benchmarks/<N>x<N>.json` holds 100 fixed scrambles per size. Every version is tested on
the first ones, so results stay comparable when the engine changes.

## Changing the network later
Loading keeps every saved weight whose shape still fits, so a wider or deeper version starts
from what was learned instead of from zero.
