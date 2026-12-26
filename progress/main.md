# Cube learner progress: variant `main`

Updated 2026-12-26 01:26 UTC · run 40 · 976,250 training steps · 157.5 h of training

**Now learning: 4x4**

| Size | Scramble depth reached | Cap | Time at cap (needs 3 h) |
|---|---|---|---|
| 2x2 | ██████████ 14 | 14 | 3.1 h |
| 3x3 | ██████████ 30 | 30 | 36.3 h |
| 4x4 | ████████░░ 39 | 50 | 0.0 h |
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
| 12-26 00:34 | 4x4 | 0/2 | - | - | 1,596,647 |
| 12-26 00:11 | 3x3 | 2/2 | 41.5 | - | 579,995 |
| 12-26 00:07 | 2x2 | 100/100 | 10.8 | 10.8 | 1,894 |
| 12-25 23:44 | 4x4 | 0/2 | - | - | 1,575,429 |
| 12-25 23:14 | 3x3 | 2/2 | 31.5 | - | 427,599 |
| 12-25 23:10 | 2x2 | 100/100 | 10.8 | 10.8 | 1,894 |
| 12-25 17:48 | 4x4 | 0/1 | - | - | 1,608,719 |
| 12-25 17:33 | 3x3 | 2/2 | 42.0 | - | 589,080 |
| 12-25 17:28 | 2x2 | 100/100 | 10.8 | 10.8 | 1,894 |
| 12-25 12:04 | 4x4 | 0/1 | - | - | 1,603,449 |
| 12-25 11:47 | 3x3 | 2/2 | 29.5 | - | 397,209 |
| 12-25 11:43 | 2x2 | 100/100 | 10.8 | 10.8 | 1,894 |

## Training log (latest first)

| When (UTC) | Size | Depth K | Loss | Steps/min | Est. moves left, random cube |
|---|---|---|---|---|---|
| 12-26 01:26 | 4x4 | 39 | 0.170 | 55 | 18.4 |
| 12-26 01:22 | 4x4 | 39 | 0.163 | 55 | 18.3 |
| 12-26 01:17 | 4x4 | 39 | 0.183 | 53 | 18.2 |
| 12-26 01:13 | 4x4 | 39 | 0.193 | 54 | 18.3 |
| 12-26 01:08 | 4x4 | 39 | 0.206 | 52 | 18.6 |
| 12-26 01:03 | 4x4 | 39 | 0.204 | 54 | 18.2 |
| 12-26 00:59 | 4x4 | 39 | 0.222 | 56 | 18.5 |
| 12-26 00:54 | 4x4 | 39 | 0.215 | 53 | 17.9 |
| 12-26 00:49 | 4x4 | 39 | 0.205 | 51 | 18.6 |
| 12-26 00:45 | 4x4 | 39 | 0.216 | 54 | 18.8 |
| 12-26 00:40 | 4x4 | 39 | 0.193 | 52 | 18.8 |
| 12-26 00:07 | 4x4 | 39 | 0.193 | 59 | 18.7 |
| 12-26 00:02 | 4x4 | 39 | 0.201 | 63 | 18.3 |
| 12-25 23:58 | 4x4 | 39 | 0.212 | 59 | 18.9 |
| 12-25 23:54 | 4x4 | 39 | 0.197 | 64 | 18.5 |

Moves count every single-layer quarter turn (inner slices included) as one move.
