# Cube learner progress: variant `main`

Updated 2026-12-23 18:18 UTC · run 27 · 788,000 training steps · 104.7 h of training

**Now learning: 3x3**

| Size | Scramble depth reached | Cap | Time at cap (needs 3 h) |
|---|---|---|---|
| 2x2 | ██████████ 14 | 14 | 3.1 h |
| 3x3 | ██████████ 30 | 30 | 16.5 h |
| 4x4 | ███████░░░ 36 | 50 | 0.0 h |
| 5x5 | ░░░░░░░░░░ 1 | 70 | 0.0 h |

## Mastery exams

To move up: 99/100 random cubes solved, and solutions no longer getting shorter over 3 exams at least 12 training hours apart. An exam stops early at 2 misses.

| When (UTC) | Size | Solved | Avg moves | Passed |
|---|---|---|---|---|
| 12-23 10:59 | 3x3 | 100/100 | 29.1 | yes |
| 12-22 20:13 | 3x3 | 95/97 | 33.0 | no |

## Tests on fully random cubes (A* on the 2x2, beam search on bigger cubes)

| When (UTC) | Size | Solved | Avg moves | Avg optimal (2x2) | Avg positions searched |
|---|---|---|---|---|---|
| 12-23 18:18 | 3x3 | 10/10 | 31.3 | - | 424,311 |
| 12-23 18:06 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-23 17:34 | 3x3 | 8/8 | 32.2 | - | 439,992 |
| 12-23 17:18 | 2x2 | 100/100 | 10.8 | 10.8 | 1,899 |
| 12-23 11:56 | 3x3 | 4/5 | 33.5 | - | 604,611 |
| 12-23 11:41 | 2x2 | 100/100 | 10.8 | 10.8 | 1,894 |
| 12-23 10:59 | 3x3 | 100/100 | 29.1 | - | 391,668 |
| 12-23 06:18 | 3x3 | 10/10 | 33.6 | - | 461,277 |
| 12-23 06:06 | 2x2 | 100/100 | 10.8 | 10.8 | 1,894 |
| 12-23 00:23 | 3x3 | 6/6 | 39.0 | - | 543,272 |
| 12-23 00:07 | 2x2 | 100/100 | 10.8 | 10.8 | 1,897 |
| 12-22 23:33 | 3x3 | 10/10 | 31.0 | - | 419,980 |

## Training log (latest first)

| When (UTC) | Size | Depth K | Loss | Steps/min | Est. moves left, random cube |
|---|---|---|---|---|---|
| 12-23 18:05 | 3x3 | 30 | 0.189 | 124 | 13.6 |
| 12-23 18:03 | 3x3 | 30 | 0.198 | 125 | 13.5 |
| 12-23 18:01 | 3x3 | 30 | 0.192 | 125 | 13.4 |
| 12-23 17:59 | 3x3 | 30 | 0.194 | 128 | 13.4 |
| 12-23 17:57 | 3x3 | 30 | 0.183 | 121 | 13.6 |
| 12-23 17:55 | 3x3 | 30 | 0.183 | 120 | 13.6 |
| 12-23 17:53 | 3x3 | 30 | 0.166 | 123 | 13.4 |
| 12-23 17:51 | 3x3 | 30 | 0.194 | 126 | 13.6 |
| 12-23 17:49 | 3x3 | 30 | 0.195 | 130 | 13.6 |
| 12-23 17:47 | 3x3 | 30 | 0.198 | 110 | 13.4 |
| 12-23 17:45 | 3x3 | 30 | 0.199 | 126 | 13.5 |
| 12-23 17:43 | 3x3 | 30 | 0.199 | 126 | 13.6 |
| 12-23 17:41 | 3x3 | 30 | 0.206 | 126 | 13.6 |
| 12-23 17:39 | 3x3 | 30 | 0.193 | 125 | 13.4 |
| 12-23 17:37 | 3x3 | 30 | 0.189 | 125 | 13.2 |

Moves count every single-layer quarter turn (inner slices included) as one move.
