# Cube learner progress: variant `main`

Updated 2026-12-26 13:02 UTC · run 42 · 1,008,100 training steps · 169.1 h of training

**Now learning: 4x4**

| Size | Scramble depth reached | Cap | Time at cap (needs 3 h) |
|---|---|---|---|
| 2x2 | ██████████ 14 | 14 | 3.1 h |
| 3x3 | ██████████ 30 | 30 | 36.3 h |
| 4x4 | ████████░░ 41 | 50 | 0.0 h |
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
| 12-26 12:07 | 4x4 | 0/1 | - | - | 1,574,412 |
| 12-26 11:52 | 3x3 | 2/2 | 33.0 | - | 451,784 |
| 12-26 11:48 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-26 06:26 | 4x4 | 0/2 | - | - | 1,593,359 |
| 12-26 05:59 | 3x3 | 2/2 | 37.5 | - | 519,567 |
| 12-26 05:56 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-26 00:34 | 4x4 | 0/2 | - | - | 1,596,647 |
| 12-26 00:11 | 3x3 | 2/2 | 41.5 | - | 579,995 |
| 12-26 00:07 | 2x2 | 100/100 | 10.8 | 10.8 | 1,894 |
| 12-25 23:44 | 4x4 | 0/2 | - | - | 1,575,429 |
| 12-25 23:14 | 3x3 | 2/2 | 31.5 | - | 427,599 |
| 12-25 23:10 | 2x2 | 100/100 | 10.8 | 10.8 | 1,894 |

## Training log (latest first)

| When (UTC) | Size | Depth K | Loss | Steps/min | Est. moves left, random cube |
|---|---|---|---|---|---|
| 12-26 13:00 | 4x4 | 41 | 0.198 | 41 | 18.6 |
| 12-26 12:54 | 4x4 | 41 | 0.203 | 40 | 19.0 |
| 12-26 12:48 | 4x4 | 41 | 0.206 | 41 | 18.7 |
| 12-26 12:42 | 4x4 | 41 | 0.218 | 42 | 18.8 |
| 12-26 12:36 | 4x4 | 41 | 0.208 | 41 | 18.7 |
| 12-26 12:30 | 4x4 | 41 | 0.198 | 41 | 19.0 |
| 12-26 12:24 | 4x4 | 41 | 0.200 | 40 | 19.0 |
| 12-26 12:17 | 4x4 | 41 | 0.187 | 42 | 18.6 |
| 12-26 12:11 | 4x4 | 41 | 0.188 | 28 | 18.7 |
| 12-26 11:45 | 4x4 | 41 | 0.197 | 48 | 19.0 |
| 12-26 11:39 | 4x4 | 41 | 0.196 | 46 | 18.8 |
| 12-26 11:34 | 4x4 | 41 | 0.174 | 46 | 19.2 |
| 12-26 11:28 | 4x4 | 41 | 0.203 | 46 | 18.9 |
| 12-26 11:23 | 4x4 | 41 | 0.202 | 47 | 18.8 |
| 12-26 11:18 | 4x4 | 41 | 0.204 | 46 | 18.7 |

Moves count every single-layer quarter turn (inner slices included) as one move.
