# Cube learner progress: variant `mlp-centres`

Updated 2026-12-30 10:07 UTC · run 14 · 2,246,000 training steps · 43.4 h of training

**Now learning: 3x3**

| Size | Scramble depth reached | Cap | Time at cap (needs 3 h) |
|---|---|---|---|
| 2x2 | ██████████ 14 | 14 | 3.0 h |
| 3x3 | ██████████ 30 | 30 | 19.9 h |
| 4x4 | ░░░░░░░░░░ 1 | 50 | 0.0 h |
| 5x5 | ░░░░░░░░░░ 1 | 70 | 0.0 h |

## Mastery exams

To move up: 99/100 random cubes solved, and solutions no longer getting shorter over 3 exams at least 12 training hours apart. An exam stops early at 2 misses.

| When (UTC) | Size | Solved | Avg moves | Passed |
|---|---|---|---|---|
| 12-30 01:14 | 3x3 | 66/68 | 27.9 | no |
| 12-29 03:09 | 3x3 | 100/100 | 25.9 | yes |
| 12-28 18:24 | 2x2 | 100/100 | 10.8 | yes |

## Tests on fully random cubes (A* on the 2x2, beam search on bigger cubes)

| When (UTC) | Size | Solved | Avg moves | Avg optimal (2x2) | Avg positions searched |
|---|---|---|---|---|---|
| 12-30 06:06 | 3x3 | 10/10 | 24.8 | - | 324,161 |
| 12-30 06:05 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-30 05:28 | 3x3 | 9/10 | 24.0 | - | 398,106 |
| 12-30 05:27 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-30 01:14 | 3x3 | 66/68 | 27.9 | - | 394,031 |
| 12-30 00:06 | 3x3 | 10/10 | 26.4 | - | 347,549 |
| 12-30 00:05 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-29 23:30 | 3x3 | 10/10 | 26.9 | - | 355,409 |
| 12-29 23:29 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-29 18:07 | 3x3 | 10/10 | 29.6 | - | 396,389 |
| 12-29 18:06 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-29 17:30 | 3x3 | 10/10 | 24.4 | - | 318,942 |

## Training log (latest first)

| When (UTC) | Size | Depth K | Loss | Steps/min | Est. moves left, random cube |
|---|---|---|---|---|---|
| 12-30 10:07 | 3x3 | 30 | 0.138 | 853 | 11.9 |
| 12-30 10:07 | 3x3 | 30 | 0.140 | 867 | 12.0 |
| 12-30 10:06 | 3x3 | 30 | 0.142 | 877 | 12.0 |
| 12-30 10:06 | 3x3 | 30 | 0.135 | 887 | 12.0 |
| 12-30 10:06 | 3x3 | 30 | 0.132 | 885 | 12.1 |
| 12-30 10:06 | 3x3 | 30 | 0.133 | 876 | 11.9 |
| 12-30 10:05 | 3x3 | 30 | 0.141 | 868 | 12.6 |
| 12-30 10:05 | 3x3 | 30 | 0.136 | 858 | 12.3 |
| 12-30 10:05 | 3x3 | 30 | 0.139 | 854 | 12.0 |
| 12-30 10:04 | 3x3 | 30 | 0.140 | 869 | 12.1 |
| 12-30 10:04 | 3x3 | 30 | 0.133 | 874 | 12.2 |
| 12-30 10:04 | 3x3 | 30 | 0.136 | 882 | 12.4 |
| 12-30 10:04 | 3x3 | 30 | 0.133 | 878 | 12.1 |
| 12-30 10:03 | 3x3 | 30 | 0.147 | 870 | 12.1 |
| 12-30 10:03 | 3x3 | 30 | 0.143 | 886 | 12.3 |

Moves count every single-layer quarter turn (inner slices included) as one move.
