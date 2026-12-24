# Cube learner progress: variant `mlp`

Updated 2026-12-24 00:01 UTC · run 22 · 3,491,000 training steps · 79.4 h of training

**Now learning: 3x3**

| Size | Scramble depth reached | Cap | Time at cap (needs 3 h) |
|---|---|---|---|
| 2x2 | ██████████ 14 | 14 | 3.5 h |
| 3x3 | ██████████ 30 | 30 | 17.9 h |
| 4x4 | ██████████ 50 | 50 | 11.3 h |
| 5x5 | ░░░░░░░░░░ 1 | 70 | 0.0 h |

## Mastery exams

To move up: 99/100 random cubes solved, and solutions no longer getting shorter over 3 exams at least 12 training hours apart. An exam stops early at 2 misses.

| When (UTC) | Size | Solved | Avg moves | Passed |
|---|---|---|---|---|
| 12-23 18:52 | 3x3 | 99/100 | 31.3 | yes |
| 12-22 18:36 | 3x3 | 99/100 | 30.1 | yes |

## Tests on fully random cubes (A* on the 2x2, beam search on bigger cubes)

| When (UTC) | Size | Solved | Avg moves | Avg optimal (2x2) | Avg positions searched |
|---|---|---|---|---|---|
| 12-23 23:30 | 3x3 | 10/10 | 31.7 | - | 431,047 |
| 12-23 23:28 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-23 18:52 | 3x3 | 99/100 | 31.3 | - | 433,100 |
| 12-23 18:07 | 3x3 | 10/10 | 30.1 | - | 406,634 |
| 12-23 18:06 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-23 17:30 | 3x3 | 10/10 | 30.1 | - | 407,644 |
| 12-23 17:29 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-23 12:08 | 3x3 | 10/10 | 33.6 | - | 461,352 |
| 12-23 12:06 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-23 11:30 | 3x3 | 10/10 | 34.7 | - | 477,603 |
| 12-23 11:29 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-23 06:07 | 3x3 | 10/10 | 27.5 | - | 368,048 |

## Training log (latest first)

| When (UTC) | Size | Depth K | Loss | Steps/min | Est. moves left, random cube |
|---|---|---|---|---|---|
| 12-24 00:01 | 3x3 | 30 | 0.142 | 637 | 12.9 |
| 12-24 00:00 | 3x3 | 30 | 0.155 | 632 | 12.9 |
| 12-24 00:00 | 3x3 | 30 | 0.148 | 618 | 13.0 |
| 12-24 00:00 | 3x3 | 30 | 0.149 | 625 | 12.8 |
| 12-23 23:59 | 3x3 | 30 | 0.149 | 602 | 12.9 |
| 12-23 23:59 | 3x3 | 30 | 0.150 | 622 | 13.1 |
| 12-23 23:58 | 3x3 | 30 | 0.147 | 630 | 13.0 |
| 12-23 23:58 | 3x3 | 30 | 0.153 | 617 | 13.1 |
| 12-23 23:58 | 3x3 | 30 | 0.154 | 625 | 13.0 |
| 12-23 23:57 | 3x3 | 30 | 0.145 | 604 | 13.3 |
| 12-23 23:57 | 3x3 | 30 | 0.147 | 627 | 12.8 |
| 12-23 23:56 | 3x3 | 30 | 0.146 | 620 | 13.0 |
| 12-23 23:56 | 3x3 | 30 | 0.145 | 621 | 12.8 |
| 12-23 23:56 | 3x3 | 30 | 0.144 | 628 | 12.9 |
| 12-23 23:55 | 3x3 | 30 | 0.141 | 601 | 13.0 |

Moves count every single-layer quarter turn (inner slices included) as one move.
