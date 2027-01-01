# cube-learner

A neural network that teaches itself to solve Rubik's cubes, starting on the 2x2 and
moving up to the 3x3, 4x4 and 5x5. It trains on GitHub Actions every 6 hours and needs
nothing else once started. **Progress: [PROGRESS.md](PROGRESS.md).**

## Ideas
- **Learns "moves left" by itself** (approximate value iteration, as in DeepCubeA):
  solved = 0; any other cube = 1 + the best estimate among the cubes one move away,
  with a frozen copy of the network giving those estimates.
- **Easy to hard, twice:** scrambles get longer as it gets accurate; it moves to a
  bigger cube only once it has mastered the current one: 99 of 100 fully random cubes
  solved, and solutions that have stopped getting shorter over three exams at least 12
  training hours apart. (Since 22 Dec; variants already on the 4x4 went back to the 3x3.)
- **Sees pieces, not stickers:** each piece = where it is, where it belongs, how it is
  turned, its type. A transformer reads any number of pieces, so one network serves
  every size and keeps what it learned.
- **Solves with batched weighted A*:** explores the cubes with the best
  0.6 x moves made + estimated moves left, scoring thousands at once.

**Since 30 Dec the 3x3 comes first:** the 4x4 variants are paused (models kept) until the 3x3 averages within 0.5
moves of optimal on 100 random cubes.

## Speed-ups
- Whole batches of cubes are numpy arrays; a move is one array operation.
- Every neighbour of a training batch is scored in one network call.
- Whole-cube rotations are removed (each cube is turned back to a standard
  orientation after every move), so rotated copies are not learned separately.
- Saves every 10 minutes and resumes after each run.

## Files
- `cube_learner/engine.py` - batch cube engine for any size
- `cube_learner/model.py` - the network
- `cube_learner/search.py` - A* solver and exact 2x2 scorer
- `cube_learner/subgoal.py` - checkpoint search (commit every few moves; experiment, not used by training);
  benchmark: `cube_learner/subgoal_bench.py`, run by hand with the `subgoal-bench` workflow
- `cube_learner/train.py` - training loop, curricula, saving, PROGRESS.md
- `cube_learner/walk3.py` - 3x3-only trainer that aims for optimal solutions (variants optimal3, optimal3-wide)
- `cube_learner/moves12.py` - 3x3-only network that scores all 12 moves in one look, learning from optimal3 (variant optimal3-moves),
  and a faster search that any of the 3x3-only networks can use
- `optimal/` - the V14 optimal solver and `prove.py`, which finds the optimal length of the 100 test cubes;
  run by hand with the `prove-optimal` workflow, answers in `benchmarks/3x3-optimal.json`
- `.github/workflows/train.yml` - the 6-hourly schedule
