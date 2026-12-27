# Cube learner progress: variant `main`

Updated 2026-12-27 12:19 UTC · run 47 · 1,072,000 training steps · 192.3 h of training

**Now learning: 4x4**

| Size | Scramble depth reached | Cap | Time at cap (needs 3 h) |
|---|---|---|---|
| 2x2 | ██████████ 14 | 14 | 3.1 h |
| 3x3 | ██████████ 30 | 30 | 36.3 h |
| 4x4 | █████████░ 46 | 50 | 0.0 h |
| 5x5 | ░░░░░░░░░░ 1 | 70 | 0.0 h |

## Mastery exams

To move up: 99/100 random cubes solved, and solutions no longer getting shorter over 3 exams at least 12 training hours apart. An exam stops early at 2 misses.

| When (UTC) | Size | Solved | Avg moves | Passed |
|---|---|---|---|---|
| 12-25 10:33 | 3x3 | 100/100 | 30.5 | yes |
| 12-24 10:59 | 3x3 | 100/100 | 29.8 | yes |
| 12-23 10:59 | 3x3 | 100/100 | 29.1 | yes |
| 12-22 20:13 | 3x3 | 95/97 | 33.0 | no |

## Tests on fully random cubes (A* on the 2x2, beam search on bigger cubes)

| When (UTC) | Size | Solved | Avg moves | Avg optimal (2x2) | Avg positions searched |
|---|---|---|---|---|---|
| 12-27 11:57 | 4x4 | 0/1 | - | - | 1,606,897 |
| 12-27 11:42 | 3x3 | 2/2 | 33.5 | - | 459,609 |
| 12-27 11:38 | 2x2 | 100/100 | 10.8 | 10.8 | 1,892 |
| 12-27 06:16 | 4x4 | 0/2 | - | - | 1,603,765 |
| 12-27 05:52 | 3x3 | 3/3 | 34.0 | - | 464,309 |
| 12-27 05:48 | 2x2 | 100/100 | 10.8 | 10.8 | 1,894 |
| 12-27 00:26 | 4x4 | 0/1 | - | - | 1,611,700 |
| 12-27 00:10 | 3x3 | 2/2 | 33.5 | - | 457,841 |
| 12-27 00:06 | 2x2 | 100/100 | 10.8 | 10.8 | 1,897 |
| 12-26 23:43 | 4x4 | 0/2 | - | - | 1,598,031 |
| 12-26 23:16 | 3x3 | 2/2 | 32.5 | - | 444,254 |
| 12-26 23:13 | 2x2 | 100/100 | 10.8 | 10.8 | 1,897 |

## Training log (latest first)

| When (UTC) | Size | Depth K | Loss | Steps/min | Est. moves left, random cube |
|---|---|---|---|---|---|
| 12-27 12:19 | 4x4 | 46 | 0.197 | 56 | 18.9 |
| 12-27 12:14 | 4x4 | 46 | 0.202 | 56 | 18.8 |
| 12-27 12:10 | 4x4 | 46 | 0.184 | 54 | 19.2 |
| 12-27 12:05 | 4x4 | 46 | 0.182 | 56 | 18.8 |
| 12-27 12:01 | 4x4 | 46 | 0.159 | 40 | 19.1 |
| 12-27 11:35 | 4x4 | 46 | 0.170 | 46 | 19.0 |
| 12-27 11:29 | 4x4 | 46 | 0.160 | 45 | 19.0 |
| 12-27 11:24 | 4x4 | 46 | 0.199 | 46 | 18.9 |
| 12-27 11:18 | 4x4 | 46 | 0.185 | 44 | 19.1 |
| 12-27 11:13 | 4x4 | 46 | 0.204 | 46 | 19.1 |
| 12-27 11:07 | 4x4 | 46 | 0.190 | 45 | 18.8 |
| 12-27 11:02 | 4x4 | 46 | 0.202 | 46 | 19.3 |
| 12-27 10:56 | 4x4 | 46 | 0.190 | 45 | 18.9 |
| 12-27 10:51 | 4x4 | 46 | 0.181 | 46 | 19.0 |
| 12-27 10:45 | 4x4 | 46 | 0.166 | 45 | 19.1 |

Moves count every single-layer quarter turn (inner slices included) as one move.
