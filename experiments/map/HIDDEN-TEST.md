# Does practising with hidden pieces help with the whole cube?

Idea (Campante, 1 Jan 2027): in some lessons the network cannot see some pieces and learns to solve only the ones it sees.
These rules were committed before any result existed. They don't change afterwards; anything added later is listed at the end.

**Claim to test:** with the same number of lessons, a network that practises half the time with a random set of pieces hidden solves whole 3x3 cubes in fewer moves than one that always sees the whole cube.

## Arms (same starting weights, same scrambles in the same order, same number of steps within a seed)
| arm | lessons | question it answers |
|---|---|---|
| whole | all whole-cube | the thing to beat |
| hidden | half with a random set of pieces hidden | the idea |
| half | `hidden` with its hidden-piece lessons deleted | do those lessons teach anything, or are they just lost time? |
| fixed | half with the 12 edges always hidden | does variety matter, or is any partial goal as good? |

Five seeds per arm. Nothing is tuned between arms.

## Measure
- **Main:** average solution length on 200 new random 3x3 cubes, search width 4,096. An unsolved cube counts as 40 moves.
- Also reported, never used to pick a winner: width 16,384 on the 100 cubes with a known lower bound, training error, and the same scores at 25% and 50% of training.
- Check that the lessons worked: `hidden` must have a lower error on hidden-piece positions than `whole`. If not, the test is broken and says nothing.

## Decision
- The unit is the seed: 5 differences (hidden minus whole), 95% t-interval.
- **Win:** the whole interval is below 0 and the average gain is at least 0.1 moves.
- **Loss:** the whole interval is above 0. **Otherwise:** undecided, and it isn't used.
- Slow starter rule: if `hidden` isn't a win but its deficit at least halves between 50% and 100% of training, all arms of `hidden` and `whole` are rerun 4 times longer before deciding.

## Steps
0. 2x2, where the truth is known for all 3,674,160 positions: same arms, exact scores, no search.
1. 3x3 as above.
2. Only if step 1 is a win: 3x3 with {symmetry on, off} x {hidden, whole}, to see whether the two gains add up or cancel out.
3. Only if step 2 keeps the gain: the 4x4.

## Added later
