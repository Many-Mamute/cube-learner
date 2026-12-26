# Cube learner progress: variant `main`

Updated 2026-12-26 17:06 UTC · run 42 · 1,018,000 training steps · 173.2 h of training

**Now learning: 4x4**

| Size | Scramble depth reached | Cap | Time at cap (needs 3 h) |
|---|---|---|---|
| 2x2 | ██████████ 14 | 14 | 3.1 h |
| 3x3 | ██████████ 30 | 30 | 36.3 h |
| 4x4 | ████████░░ 42 | 50 | 0.0 h |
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
| 12-26 17:06 | 4x4 | 42 | 0.173 | 42 | 18.9 |
| 12-26 17:00 | 4x4 | 42 | 0.183 | 40 | 18.3 |
| 12-26 16:54 | 4x4 | 42 | 0.194 | 41 | 18.2 |
| 12-26 16:47 | 4x4 | 42 | 0.185 | 40 | 18.3 |
| 12-26 16:41 | 4x4 | 42 | 0.175 | 41 | 18.2 |
| 12-26 16:35 | 4x4 | 42 | 0.193 | 40 | 18.4 |
| 12-26 16:29 | 4x4 | 42 | 0.163 | 40 | 18.1 |
| 12-26 16:22 | 4x4 | 42 | 0.183 | 41 | 18.6 |
| 12-26 16:16 | 4x4 | 42 | 0.181 | 40 | 18.3 |
| 12-26 16:10 | 4x4 | 42 | 0.201 | 42 | 18.7 |
| 12-26 16:04 | 4x4 | 42 | 0.215 | 40 | 18.7 |
| 12-26 15:58 | 4x4 | 42 | 0.193 | 40 | 18.5 |
| 12-26 15:52 | 4x4 | 42 | 0.198 | 41 | 18.5 |
| 12-26 15:46 | 4x4 | 42 | 0.208 | 41 | 18.6 |
| 12-26 15:40 | 4x4 | 42 | 0.195 | 41 | 18.1 |

Moves count every single-layer quarter turn (inner slices included) as one move.
