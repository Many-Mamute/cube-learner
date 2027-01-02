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
