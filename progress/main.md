# Cube learner progress: variant `main`

Updated 2026-12-24 13:25 UTC · run 31 · 868,759 training steps · 121.7 h of training

**Now learning: 3x3**

| Size | Scramble depth reached | Cap | Time at cap (needs 3 h) |
|---|---|---|---|
| 2x2 | ██████████ 14 | 14 | 3.1 h |
| 3x3 | ██████████ 30 | 30 | 25.7 h |
| 4x4 | ███████░░░ 36 | 50 | 0.0 h |
| 5x5 | ░░░░░░░░░░ 1 | 70 | 0.0 h |

## Mastery exams

To move up: 99/100 random cubes solved, and solutions no longer getting shorter over 3 exams at least 12 training hours apart. An exam stops early at 2 misses.

| When (UTC) | Size | Solved | Avg moves | Passed |
|---|---|---|---|---|
| 12-24 10:59 | 3x3 | 100/100 | 29.8 | yes |
| 12-23 10:59 | 3x3 | 100/100 | 29.1 | yes |
| 12-22 20:13 | 3x3 | 95/97 | 33.0 | no |

## Tests on fully random cubes (A* on the 2x2, beam search on bigger cubes)

| When (UTC) | Size | Solved | Avg moves | Avg optimal (2x2) | Avg positions searched |
|---|---|---|---|---|---|
| 12-24 11:53 | 3x3 | 10/10 | 31.2 | - | 423,005 |
| 12-24 11:38 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-24 10:59 | 3x3 | 100/100 | 29.8 | - | 402,635 |
| 12-24 06:17 | 3x3 | 10/10 | 29.3 | - | 394,532 |
| 12-24 06:05 | 2x2 | 100/100 | 10.8 | 10.8 | 1,894 |
| 12-23 23:55 | 3x3 | 10/10 | 30.3 | - | 408,937 |
| 12-23 23:39 | 2x2 | 100/100 | 10.8 | 10.8 | 1,894 |
| 12-23 18:18 | 3x3 | 10/10 | 31.3 | - | 424,311 |
| 12-23 18:06 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-23 17:34 | 3x3 | 8/8 | 32.2 | - | 439,992 |
| 12-23 17:18 | 2x2 | 100/100 | 10.8 | 10.8 | 1,899 |
| 12-23 11:56 | 3x3 | 4/5 | 33.5 | - | 604,611 |

## Training log (latest first)

| When (UTC) | Size | Depth K | Loss | Steps/min | Est. moves left, random cube |
|---|---|---|---|---|---|
| 12-24 13:25 | 3x3 | 30 | 0.211 | 68 | 13.6 |
| 12-24 13:21 | 3x3 | 30 | 0.201 | 67 | 13.7 |
| 12-24 13:18 | 3x3 | 30 | 0.204 | 66 | 13.8 |
| 12-24 13:14 | 3x3 | 30 | 0.206 | 67 | 13.6 |
| 12-24 13:10 | 3x3 | 30 | 0.200 | 68 | 14.0 |
| 12-24 13:06 | 3x3 | 30 | 0.189 | 66 | 13.7 |
| 12-24 13:03 | 3x3 | 30 | 0.201 | 67 | 13.9 |
| 12-24 12:59 | 3x3 | 30 | 0.179 | 66 | 13.5 |
| 12-24 12:55 | 3x3 | 30 | 0.196 | 69 | 13.7 |
| 12-24 12:51 | 3x3 | 30 | 0.196 | 68 | 13.7 |
| 12-24 12:48 | 3x3 | 30 | 0.200 | 67 | 13.9 |
| 12-24 12:44 | 3x3 | 30 | 0.203 | 67 | 14.0 |
| 12-24 12:40 | 3x3 | 30 | 0.213 | 68 | 13.9 |
| 12-24 12:37 | 3x3 | 30 | 0.200 | 65 | 14.1 |
| 12-24 12:33 | 3x3 | 30 | 0.197 | 68 | 14.2 |

Moves count every single-layer quarter turn (inner slices included) as one move.
