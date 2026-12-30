# Cube learner progress: variant `mlp-centres`

Updated 2026-12-30 04:37 UTC · run 12 · 1,919,000 training steps · 37.9 h of training

**Now learning: 3x3**

| Size | Scramble depth reached | Cap | Time at cap (needs 3 h) |
|---|---|---|---|
| 2x2 | ██████████ 14 | 14 | 3.0 h |
| 3x3 | ██████████ 30 | 30 | 17.0 h |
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
| 12-30 01:14 | 3x3 | 66/68 | 27.9 | - | 394,031 |
| 12-30 00:06 | 3x3 | 10/10 | 26.4 | - | 347,549 |
| 12-30 00:05 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-29 23:30 | 3x3 | 10/10 | 26.9 | - | 355,409 |
| 12-29 23:29 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-29 18:07 | 3x3 | 10/10 | 29.6 | - | 396,389 |
| 12-29 18:06 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-29 17:30 | 3x3 | 10/10 | 24.4 | - | 318,942 |
| 12-29 17:29 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-29 12:08 | 3x3 | 9/10 | 27.9 | - | 452,005 |
| 12-29 12:06 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-29 11:29 | 3x3 | 10/10 | 28.1 | - | 374,750 |

## Training log (latest first)

| When (UTC) | Size | Depth K | Loss | Steps/min | Est. moves left, random cube |
|---|---|---|---|---|---|
| 12-30 04:37 | 3x3 | 30 | 0.135 | 1300 | 12.1 |
| 12-30 04:37 | 3x3 | 30 | 0.120 | 1303 | 12.0 |
| 12-30 04:37 | 3x3 | 30 | 0.132 | 1293 | 12.2 |
| 12-30 04:36 | 3x3 | 30 | 0.137 | 1285 | 12.1 |
| 12-30 04:36 | 3x3 | 30 | 0.127 | 1286 | 12.0 |
| 12-30 04:36 | 3x3 | 30 | 0.122 | 1286 | 12.0 |
| 12-30 04:36 | 3x3 | 30 | 0.120 | 1288 | 12.1 |
| 12-30 04:36 | 3x3 | 30 | 0.146 | 1277 | 12.2 |
| 12-30 04:35 | 3x3 | 30 | 0.137 | 1277 | 12.0 |
| 12-30 04:35 | 3x3 | 30 | 0.137 | 1279 | 12.0 |
| 12-30 04:35 | 3x3 | 30 | 0.134 | 1290 | 12.3 |
| 12-30 04:35 | 3x3 | 30 | 0.134 | 1274 | 12.0 |
| 12-30 04:35 | 3x3 | 30 | 0.137 | 1276 | 12.2 |
| 12-30 04:35 | 3x3 | 30 | 0.136 | 1291 | 12.2 |
| 12-30 04:34 | 3x3 | 30 | 0.134 | 1296 | 12.2 |

Moves count every single-layer quarter turn (inner slices included) as one move.
