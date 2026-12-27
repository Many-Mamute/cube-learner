# Cube learner progress: variant `main`

Updated 2026-12-27 00:47 UTC · run 45 · 1,038,000 training steps · 180.8 h of training

**Now learning: 4x4**

| Size | Scramble depth reached | Cap | Time at cap (needs 3 h) |
|---|---|---|---|
| 2x2 | ██████████ 14 | 14 | 3.1 h |
| 3x3 | ██████████ 30 | 30 | 36.3 h |
| 4x4 | █████████░ 44 | 50 | 0.0 h |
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
| 12-27 00:26 | 4x4 | 0/1 | - | - | 1,611,700 |
| 12-27 00:10 | 3x3 | 2/2 | 33.5 | - | 457,841 |
| 12-27 00:06 | 2x2 | 100/100 | 10.8 | 10.8 | 1,897 |
| 12-26 23:43 | 4x4 | 0/2 | - | - | 1,598,031 |
| 12-26 23:16 | 3x3 | 2/2 | 32.5 | - | 444,254 |
| 12-26 23:13 | 2x2 | 100/100 | 10.8 | 10.8 | 1,897 |
| 12-26 17:50 | 4x4 | 0/1 | - | - | 1,581,871 |
| 12-26 17:33 | 3x3 | 2/2 | 33.0 | - | 451,356 |
| 12-26 17:29 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-26 12:07 | 4x4 | 0/1 | - | - | 1,574,412 |
| 12-26 11:52 | 3x3 | 2/2 | 33.0 | - | 451,784 |
| 12-26 11:48 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |

## Training log (latest first)

| When (UTC) | Size | Depth K | Loss | Steps/min | Est. moves left, random cube |
|---|---|---|---|---|---|
| 12-27 00:47 | 4x4 | 44 | 0.163 | 63 | 18.6 |
| 12-27 00:43 | 4x4 | 44 | 0.177 | 59 | 18.7 |
| 12-27 00:39 | 4x4 | 44 | 0.181 | 58 | 18.5 |
| 12-27 00:34 | 4x4 | 43 | 0.175 | 61 | 18.5 |
| 12-27 00:30 | 4x4 | 43 | 0.175 | 58 | 18.6 |
| 12-27 00:05 | 4x4 | 43 | 0.176 | 47 | 18.7 |
| 12-27 00:00 | 4x4 | 43 | 0.182 | 45 | 18.5 |
| 12-26 23:54 | 4x4 | 43 | 0.178 | 47 | 18.7 |
| 12-26 23:49 | 4x4 | 43 | 0.168 | 47 | 18.2 |
| 12-26 23:12 | 4x4 | 43 | 0.163 | 50 | 18.4 |
| 12-26 23:07 | 4x4 | 43 | 0.163 | 51 | 18.6 |
| 12-26 23:02 | 4x4 | 43 | 0.153 | 50 | 18.5 |
| 12-26 22:57 | 4x4 | 43 | 0.170 | 53 | 18.4 |
| 12-26 22:53 | 4x4 | 43 | 0.180 | 52 | 18.4 |
| 12-26 22:48 | 4x4 | 43 | 0.174 | 52 | 18.4 |

Moves count every single-layer quarter turn (inner slices included) as one move.
