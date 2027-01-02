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


# 28 Dec: same-coloured centres (`SAME_CENTRES=1`, off by default)
- **Problem:** on a real 4x4 the four centres of one colour are interchangeable, but the network, the training
  scrambles and the search's duplicate check see 24 different centres. `is_solved` accepts any arrangement, yet the
  networks rate solved cubes with same-coloured centres swapped as far from solved (average main 10.2, mlp 5.1,
  mlp-improved 3.0; should be 0). There are about 95 million such arrangements, and random cubes can end in any of them.
- **Fix:** `Cube(n, same_centres=True)` renames same-coloured centres into one standard labelling after every move, so
  cubes that look the same are stored the same. On odd N it also ignores how the middle centres are spun (a solved 3x3
  with its U centre spun is not recognised as solved without this).
- **Test (4x4 only, plain network, 2 seeds each, ~37 min on one core, 27,000-29,000 steps, depth 14-15; beam width 100,
  40 cubes per seed, solved out of 80):**

| Scramble moves | without fix | with fix | without fix, centres swapped | with fix, centres swapped |
|---|---|---|---|---|
| 6 | 80 | 80 | 51 | 80 |
| 8 | 79 | 78 | 38 | 78 |
| 10 | 78 | 73 | 26 | 73 |
| 12 | 67 | 54 | 11 | 54 |

- **Not shown:** that this alone solves random 4x4 cubes; that needs a long training run. Without swapped centres the fix
  was somewhat worse at 10-12 moves (it had slightly fewer steps). `mlp` is also weak close to solved: with beam width 200
  it solved 6/10 cubes at 6 moves and 1/10 at 14, although its depth shows 50/50, because depth rises after
  5,000 steps whatever the result.
- **Use:** only for a variant trained with it from the start; older models learned the other labelling.
- **Now training:** `mlp-centres`, started 28 Dec from zero. It is `mlp` with only this setting changed, so compare it with
  `mlp`'s history: hours to master the 3x3, then its 4x4 exams.


# 31 Dec: 3x3 training on ARM machines with 16-bit maths (`optimal3`, `optimal3-wide`)
- **Where the time goes:** ~95% of a training step is the network's matrix maths; making and shuffling the cubes is under 1%.
- **Machines:** training steps per minute on GitHub's free machines (`experiments/speed/bench.py`; the small network is 512 wide):

| Machine | Small, 32-bit | Small, 16-bit | Wide, 32-bit | Wide, 16-bit |
|---|---|---|---|---|
| x86 (AMD EPYC 7763), 4 threads, as before | 421 | 12 | 121 | 2 |
| x86, 2 threads | 542 | - | 151 | - |
| ARM (Neoverse-N2), 4 threads | 613 | 1,553 | 165 | 484 |
| Mac (M2 Pro), 5 threads | 1,336 | 28 | 562 | 7 |

- **Same learning:** 4,000 steps on the same cubes ended at loss 10.875 (32-bit) and 10.877 (16-bit) from zero, and at 9.026 for both
  from a copy of `optimal3` (averaged network, 312,000 separate examples; one run each, `experiments/speed/quality.py`).
- **Change:** both variants run on ARM. `walk3.py` uses 16-bit only there, and 2 threads on x86.
- **Not shown:** that more steps bring solutions closer to optimal. The learning-rate schedule still counts hours, not steps.


# 1 Jan: one look scores all 12 moves (`optimal3-moves`, `cube_learner/moves12.py`)
- **Idea (Campante):** label the 12 moves and let the network judge them from the cube itself, instead of making every move and
  looking at 12 cubes. The labels existed already (0 to 11); the output becomes 12 numbers instead of 1.
- **Close relatives:** Q* search ([2102.04518](https://arxiv.org/abs/2102.04518)) and FrugalCube
  ([2612.07292](https://arxiv.org/abs/2612.07292)), which solves 84% of 3x3 cubes optimally with one look per cube. Two tricks from it
  need no training and work with our existing networks: the cube and its inverse share one search, and a table of all
  983,926 cubes within 6 moves of solved ends the search early.
- **Needs its own network:** copies of `optimal3` and `optimal3-wide` learned far slower than a network from zero. They know how
  far a cube is, not which way to turn. So it starts from zero, with `optimal3` as its teacher.
- **What to learn** (about 1 minute each, how closely the ranking of the moves follows `optimal3`'s, 1 = exactly): the 12 scores 0.53, the
  teacher's preferences 0.37-0.39, the move that undoes the scramble 0.31. After 25 minutes on the 12 scores: 0.73, still rising.
- **Alone it is not accurate enough yet,** so the search uses both: it shortlists 1.5x as many moves as are kept, and `optimal3`
  looks at those only and decides.
- **Result,** all 100 test cubes, same machine, 16-bit maths, 25 minutes of training:

| Search | Cubes kept | Avg moves | Seconds per cube |
|---|---|---|---|
| `optimal3`, as tested until now | 8,192 | 22.86 | 4.1 |
| `optimal3` + inverse + table | 8,192 | 22.46 | 2.4 |
| both networks + inverse + table | 8,192 | 22.68 | 0.9 |
| both networks + inverse + table | 16,384 | 22.38 | 1.8 |
| both networks + inverse + table | 24,576 | 22.24 | 2.4 |

  All solved. In equal time both networks need 0.22 fewer moves than `optimal3` with the same two tricks (standard error 0.09).
- **Very wide search,** 131,072 kept, all 100 cubes:

| Search | Avg moves | Above optimal, at most | Proven optimal | Network looks per cube |
|---|---|---|---|---|
| early `optimal3-wide` alone (31 Dec exam) | 21.74 | 1.08 | 48 | 21.2 million |
| both networks, `optimal3-wide` decides | 21.52 | 0.86 | 58 | 3.5 million |

  About 23 seconds per cube (timed on cubes 0 to 19; 11 seconds with `optimal3` deciding). Six solutions reached a length already proven
  minimal, so 84 of the 100 cubes now have a proven answer, up from 78. The goal of 0.5 is not reached. `optimal3-wide` has trained
  since its exam, so part of the gain is its own.
- **Other networks are not affected:** new trainer, own branch for its model, and `optimal3`'s saved model is only read. It uses one more free
  GitHub machine.
- **Not shown:** whether long training lets it drop the teacher, or how it does on GitHub's ARM machines (measured on an Intel one).


# 2 Jan: search width against solution length and solving time
All 100 test cubes, fixed copies of the networks (`width-sweep` branch, `experiments/width/`), GitHub ARM machines, solving time only,
12-move network shortlisting. Times are the sum over the 100 cubes, one cube at a time.

| Cubes kept | `optimal3` decides: avg moves | time | `optimal3-wide` decides: avg moves | time |
|---|---|---|---|---|
| 16 | 37.84 (49 solved) | 11 s | 38.56 (63 solved) | 13 s |
| 64 | 33.56 (87 solved) | 12 s | 32.50 (94 solved) | 15 s |
| 256 | 27.92 (99 solved) | 10 s | 27.08 | 22 s |
| 1,024 | 25.00 | 24 s | 24.78 | 53 s |
| 4,096 | 23.26 | 74 s | 23.08 | 2.6 min |
| 8,192 | 22.82 | 2.7 min | 22.70 | 4.9 min |
| 16,384 | 22.36 | 5.0 min | 22.12 | 10 min |
| 32,768 | 22.20 | 9.5 min | 21.76 | 18 min |
| 65,536 | 21.82 | 18 min | 21.62 | 37 min |
| 131,072 | 21.66 | 34 min | 21.52 | 69 min |
| 262,144 | 21.40 | 61 min | 21.38 | 2.1 h |
| 524,288 | 21.30 | 2.0 h | 21.26 | 4.1 h |
| 1,048,576 | 21.16 | 3.9 h | 21.10 | 7.8 h |

Gains have not stopped at the widest setting. At 1,048,576 the average is at most 0.44 (`optimal3-wide`) above optimal, the first time
under the 0.5 goal.


# 2 Jan: second full test of the 3x3 networks (`optimal3-wide` at 65 h, `optimal3-moves` at 12 h)
Two-network search, 131,072 kept, `optimal3-wide` decides, all 100 test cubes solved. "Above optimal" is measured against today's proven
minimums, so it is an upper limit. Lines: `benchmarks/proofs/exam_2jan_optimal3-moves_with_optimal3-wide.jsonl`.

| Networks | Search | Avg moves | Above optimal, at most | Proven optimal |
|---|---|---|---|---|
| 31 Dec, `optimal3-wide` at 12.5 h | alone | 21.74 | 1.08 | 48 |
| 1 Jan copies | both networks | 21.52 | 0.86 | 59 |
| 2 Jan | both networks | 21.48 | 0.82 | 61 |

- **Since 1 Jan:** 0.04 fewer moves, standard error 0.06 on the same cubes, so no measurable gain from the extra training.
- **Since 31 Dec:** 0.26 fewer (standard error 0.10), but the search changed too, so this doesn't show how much training gave.
- **Not shown:** what the last 31 of the 96 planned hours bring, where the learning rate falls from 2.5e-4 to 2e-5.
