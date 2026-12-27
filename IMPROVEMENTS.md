# Improvements from the 20 Dec diagnosis

Turned on with `IMPROVED=1`. Running from the run starting ~00:30 UTC on 21 Dec, for **main** and **big**.
**reuse8** (same network as main) and the **mlp** trial stay unchanged, so the effect can be measured.

## What the saved networks showed (20 Dec, 15:25 UTC models)
Average "moves left" each network predicts for 3x3 cubes scrambled by k random moves:

| k | 4 | 8 | 12 | 16 | 20 | 30 | 100 (random) |
|---|---|---|---|---|---|---|---|
| main | 3.2 | 6.2 | 8.6 | 9.8 | 10.6 | 11.8 | 12.1 |
| reuse8 | 3.2 | 5.9 | 7.9 | 8.7 | 9.5 | 10.3 | 10.5 |
| big | 3.3 | 6.5 | 8.5 | 9.7 | 10.4 | 11.2 | 11.5 |

- The estimates are sensible up to ~10 moves, then flatten at 10-12. Within 12 moves one can reach at most
  ~1 in 100,000 of the 4.3x10^19 positions, so almost every random cube needs 16+ moves: the network is
  far too low there, and the search has almost nothing to steer by.
- Walking straight to solved works for 95% of 6-move scrambles, 72% at 9, 30% at 12, 12% at 16 (main).
  "Depth 30/30" was reached because depth goes up after 5,000 steps whatever the result.
- Also too low on the 2x2: ~9.0 predicted vs 10.8 true on random cubes. The 2x2 is small enough for the
  search to find the optimal answer anyway; the 3x3 is not.
- No sign of 2x2 habits hurting the 3x3: scrambling only the corners or only the edges raises the
  estimate by about the same amount, and every 2x2 test is still 100% optimal.

## The three changes
1. **Less pessimistic training answers (double estimate).** The answer for a cube was
   1 + the lowest of 18 guesses by the frozen network. The lowest of several noisy guesses is biased low,
   and the bias builds up with every step away from solved. Now the learning network picks the best
   neighbour and the frozen network scores it (as in Double DQN). Cost: one more network pass when
   making answers (fewer steps per minute; see the first run's log).
2. **Depth only goes up when the network can still tell depths apart.** After 5,000 steps at depth K,
   K goes up only if cubes scrambled K moves get estimates at least 0.3 higher than cubes scrambled K-2
   moves (checked every 1,000 steps), or after 15,000 steps at most. Walking straight to solved 85% of
   the time still moves it up at once. Depth never goes down, so main (already at 30/30) is unaffected
   on the 3x3; it applies to big's 3x3 and to every variant's 4x4/5x5.
3. **More of the time spent learning the current size.** Practice on smaller sizes drops from 25% to
   10% of batches (each run still ends with the full 2x2 forgetting check), and promotion screens run
   every 15,000 steps instead of every 5,000 (each takes up to 8 minutes).

## How to judge it
Compare main with reuse8 after a few runs: the estimate for random 3x3 cubes (should rise toward
16-20 instead of staying ~12), the beam-search 3x3 test results, and the 2x2 forgetting check
(must stay 100%). If main falls behind reuse8, set `improved` back to off in the workflow.


# 27 Dec: `mlp-improved` replaces `big`
- **Why:** `big` managed ~25 steps/min against ~670 for `mlp`. `mlp` mastered the 3x3 but then spent 41 h at the
  4x4 depth cap with 0 random 4x4 cubes solved, and its estimate for random 4x4 cubes is low (~17), the problem
  the three changes above target.
- **What:** `mlp-improved` = `mlp` with `IMPROVED=1`, started from a copy of `mlp`'s model (6.9M steps, 4x4 at 50/50).
  The two differ only in that setting, so any gap that opens between them is its effect.
- **How to judge it:** after several days, compare their estimates for random 4x4 cubes and their 4x4 exams.
- `big` is paused, not deleted: its model is on branch `models-big`.
