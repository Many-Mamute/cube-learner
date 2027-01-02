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

### Correction: pieces, not places, and exact answers (added 1 Jan, 19:25, before any result of it)
Two faults in how the idea was built, found while asking why it lost on the 2x2:
1. `hidden` and `fixed` hide PLACES: the network isn't told what sits in some slots. It then can't know where the wanted pieces are. Checked on all 2x2 positions: with 3 places shown, what is shown decides the distance for 3% of the views; with 3 pieces shown, for 100%.
2. The answer was the scramble length (1 to 14). With one piece shown the true distance is at most 3 or 4, so many answers were far too high.

New arms (2x2, hidden2.py), same start, scrambles and number of steps as before:
- `pieces`: shows where a random set of pieces is; answer = scramble length.
- `exact`: the same lessons as `pieces`; answer = exact distance of those pieces. Lessons with the whole cube are unchanged in both.

Measure: share of all 3,674,160 positions solved optimally without search, starts 0, 1, 2, against `whole`.
- An arm that beats `whole` in all three starts goes on to starts 3 and 4 and to the 3x3.
- If it loses but at least halves the deficit between 8,000 and 32,000 steps, it also goes on.
The 3x3 runs already started keep hiding places. They are finished and reported as that, and do not decide about hiding pieces.

### Results and next step (1 Jan, 22:50)
3x3, hiding places, 5 starts, by the rules at the top: `hidden` beats `whole` by 0.22 moves (95% interval 0.04 to 0.41) at width 4,096. Half of that comes from cubes that `whole` didn't solve at all. With a search of 16,384 the two are level (0.05 worse, interval -0.05 to +0.16).
2x2, hiding pieces, 32,000 steps, 5 starts: `exact` 15.1% and `pieces` 13.4% against 17.1% for `whole`. The deficit did not halve, so by the rule above it would stop here.
It goes on to the 3x3 anyway: hiding places lost on the 2x2 in the same way and then won on the 3x3, so the 2x2 does not predict the 3x3. Arms `pieces` and `exact` of hidden.py, starts 0 to 4, same measure and same win rule against `whole`.

### Verdict on hiding pieces, 3x3, 5 starts (2 Jan, 05:20)
`exact` beats `whole` by 0.67 moves (95% interval 0.28 to 1.05) at width 4,096, ahead in all 5 starts: a win by the rules. Counting only cubes solved by both it is 0.56 (0.27 to 0.85), and with a search of 16,384 it is 0.20 (0.10 to 0.31), also in all 5 starts.
`pieces` (same lessons, answered with the scramble length) is 0.29 better (0.03 to 0.56) at width 4,096 and level at 16,384. So the exact answers matter as much as the hiding.
