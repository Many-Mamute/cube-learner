# Cube learner progress: variant `main`

Updated 2026-12-25 23:07 UTC · run 38 · 972,000 training steps · 155.2 h of training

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
| 12-25 17:48 | 4x4 | 0/1 | - | - | 1,608,719 |
| 12-25 17:33 | 3x3 | 2/2 | 42.0 | - | 589,080 |
| 12-25 17:28 | 2x2 | 100/100 | 10.8 | 10.8 | 1,894 |
| 12-25 12:04 | 4x4 | 0/1 | - | - | 1,603,449 |
| 12-25 11:47 | 3x3 | 2/2 | 29.5 | - | 397,209 |
| 12-25 11:43 | 2x2 | 100/100 | 10.8 | 10.8 | 1,894 |
| 12-25 10:33 | 3x3 | 100/100 | 30.5 | - | 412,159 |
| 12-25 06:21 | 3x3 | 9/10 | 33.1 | - | 526,295 |
| 12-25 06:07 | 2x2 | 100/100 | 10.8 | 10.8 | 1,899 |
| 12-25 05:39 | 3x3 | 7/7 | 33.7 | - | 460,994 |
| 12-25 05:23 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-25 00:01 | 3x3 | 8/8 | 35.0 | - | 482,745 |

## Training log (latest first)

| When (UTC) | Size | Depth K | Loss | Steps/min | Est. moves left, random cube |
|---|---|---|---|---|---|
| 12-25 23:07 | 4x4 | 39 | 0.205 | 49 | 18.5 |
| 12-25 23:02 | 4x4 | 39 | 0.213 | 48 | 18.6 |
| 12-25 22:57 | 4x4 | 39 | 0.189 | 49 | 18.5 |
| 12-25 22:51 | 4x4 | 38 | 0.208 | 48 | 18.3 |
| 12-25 22:46 | 4x4 | 38 | 0.190 | 49 | 18.6 |
| 12-25 22:41 | 4x4 | 38 | 0.178 | 48 | 18.4 |
| 12-25 22:36 | 4x4 | 38 | 0.195 | 49 | 18.6 |
| 12-25 22:31 | 4x4 | 38 | 0.198 | 48 | 18.6 |
| 12-25 22:26 | 4x4 | 38 | 0.185 | 49 | 18.6 |
| 12-25 22:21 | 4x4 | 38 | 0.198 | 49 | 18.1 |
| 12-25 22:16 | 4x4 | 38 | 0.183 | 50 | 18.4 |
| 12-25 22:10 | 4x4 | 38 | 0.187 | 49 | 18.6 |
| 12-25 22:05 | 4x4 | 38 | 0.171 | 50 | 18.3 |
| 12-25 22:00 | 4x4 | 38 | 0.198 | 47 | 18.7 |
| 12-25 21:55 | 4x4 | 38 | 0.214 | 49 | 18.4 |

Moves count every single-layer quarter turn (inner slices included) as one move.
