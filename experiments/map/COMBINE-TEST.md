# Do the winning 3x3 ideas add up?

Written 2 Jan 2027, 05:45, before any result. Each idea won on its own before: symmetry (s), partner (p) with scan (c), hidden pieces with exact answers (h).

- **Arms:** none, s, pc, h, spc, sh, pch, spch (three.py). Starts 0, 1, 2. Scrambles up to 22 moves.
- **Same for all:** 170 minutes on one core, four arms at once on one machine, width 512 (768 with symmetry; a step then takes about a third longer, and the clock is what is held equal).
- **Main measure:** average length on the 100 test cubes, search width 16,384. Unsolved cubes count as 40.
- **An idea earns its place** if, averaged over the four pairs of arms that differ only in it, it is better in all 3 starts and by at least 0.1 on average.
- **Next:** the arm with the lowest average gets 5 hours on four cores, and is compared with optimal3 (22.38 at width 16,384) and as the 3x3 part of the 4x4 solver.
- **Known limits:** one training length. An idea that loses here may still win with longer training, so a loss means "not now", not "never". `h` uses exact answers for all 12 moves, while the first test used 2 of them.

# Scan inputs for the fold of the 4x4

- **Arms:** symmetric 768 with and without the scan (scan4.py), starts 1 and 2, 170 minutes on four cores.
- **Measure:** average fold length of 40 cubes at search width 8,192. The scan earns its place if it is better in both starts and by at least 0.2 on average; then it gets long training.

# Student improves teacher

- The direct 4x4 network looks for a shorter ending of the best public solutions of cubes 900 to 929 (improve.py), from 16, 20, 24, 28 and 32 moves before the end. Every shorter one is replayed on the whole cube.
- Any improvement counts, since these are the best known. None does not rule the loop out: the network has had 75 minutes of training so far, and its longer run is repeated here when ready.

## Results (2 Jan, 11:20; start 2 of the first four arms still running)

**3x3, width 16,384:** none 23.48, 23.88; s 23.02, 22.96; pc 22.74, 22.88; h 23.64, 23.74; sh 22.88, 22.94, 23.18; pch 22.92, 22.90, 22.82; **spc 22.28, 22.22, 22.26**; spch 22.46, 22.26, 22.38.
- Symmetry and partner with scan each help, and they add up. spc after 170 minutes on one core is level with optimal3 (22.38).
- Hidden pieces add nothing here, neither alone nor on top. The earlier win was after 30,000 steps; this is after about 65,000. So hiding speeds up the start of training at best.

**Scan inputs for the fold:** worse in both starts. 27 and 31 of 40 cubes folded, in 30.7 and 29.9 moves, against 40 and 38 in 26.3 and 27.5 without. Yet the training error on distance is lower with the scan (10.37, 10.38 against 10.64, 10.86). Open question, not a closed one: see below.
- Guess to test: the search looks for positions with small numbers, so it finds the ones where all parts look close while the whole is not. Random scrambles hardly contain such positions, so the network never learnt to distrust them. Test: compare predicted and real distance on positions from its own search, and train on those.

**Student on the best public solutions, 75 minutes of training, width 32,768:** 1 of 30 got shorter (cube 924, 47 to 45 moves, replayed).
