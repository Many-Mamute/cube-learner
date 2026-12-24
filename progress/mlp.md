# Cube learner progress: variant `mlp`

Updated 2026-12-24 19:40 UTC · run 29 · 4,247,400 training steps · 98.9 h of training

**Now learning: 4x4**

| Size | Scramble depth reached | Cap | Time at cap (needs 3 h) |
|---|---|---|---|
| 2x2 | ██████████ 14 | 14 | 3.5 h |
| 3x3 | ██████████ 30 | 30 | 27.0 h |
| 4x4 | ██████████ 50 | 50 | 12.0 h |
| 5x5 | ░░░░░░░░░░ 1 | 70 | 0.0 h |

## Mastery exams

To move up: 99/100 random cubes solved, and solutions no longer getting shorter over 3 exams at least 12 training hours apart. An exam stops early at 2 misses.

| When (UTC) | Size | Solved | Avg moves | Passed |
|---|---|---|---|---|
| 12-24 18:02 | 4x4 | 0/2 | - | no |
| 12-24 18:00 | 3x3 | 100/100 | 30.5 | yes |
| 12-23 18:52 | 3x3 | 99/100 | 31.3 | yes |
| 12-22 18:36 | 3x3 | 99/100 | 30.1 | yes |

## Tests on fully random cubes (A* on the 2x2, beam search on bigger cubes)

| When (UTC) | Size | Solved | Avg moves | Avg optimal (2x2) | Avg positions searched |
|---|---|---|---|---|---|
| 12-24 18:18 | 4x4 | 0/10 | - | - | 1,671,631 |
| 12-24 18:09 | 3x3 | 13/14 | 34.6 | - | 526,943 |
| 12-24 18:05 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-24 18:02 | 4x4 | 0/2 | - | - | 1,671,523 |
| 12-24 18:00 | 3x3 | 100/100 | 30.5 | - | 413,201 |
| 12-24 17:30 | 3x3 | 10/10 | 32.4 | - | 441,292 |
| 12-24 17:28 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-24 12:07 | 3x3 | 10/10 | 31.3 | - | 424,065 |
| 12-24 12:05 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-24 11:31 | 3x3 | 10/10 | 31.0 | - | 419,822 |
| 12-24 11:28 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-24 06:07 | 3x3 | 10/10 | 31.5 | - | 428,713 |

## Training log (latest first)

| When (UTC) | Size | Depth K | Loss | Steps/min | Est. moves left, random cube |
|---|---|---|---|---|---|
| 12-24 19:39 | 4x4 | 50 | 0.088 | 1006 | 5.6 |
| 12-24 19:39 | 4x4 | 50 | 0.089 | 1002 | 5.4 |
| 12-24 19:39 | 4x4 | 50 | 0.092 | 994 | 5.7 |
| 12-24 19:39 | 4x4 | 50 | 0.083 | 980 | 5.6 |
| 12-24 19:38 | 4x4 | 50 | 0.094 | 1009 | 5.6 |
| 12-24 19:38 | 4x4 | 50 | 0.093 | 1004 | 5.4 |
| 12-24 19:38 | 4x4 | 50 | 0.092 | 1006 | 5.3 |
| 12-24 19:38 | 4x4 | 50 | 0.095 | 996 | 5.3 |
| 12-24 19:37 | 4x4 | 50 | 0.094 | 990 | 5.3 |
| 12-24 19:37 | 4x4 | 50 | 0.096 | 989 | 5.3 |
| 12-24 19:37 | 4x4 | 50 | 0.094 | 1004 | 5.3 |
| 12-24 19:37 | 4x4 | 50 | 0.110 | 999 | 5.5 |
| 12-24 19:36 | 4x4 | 50 | 0.105 | 1003 | 5.2 |
| 12-24 19:36 | 4x4 | 50 | 0.104 | 1012 | 5.0 |
| 12-24 19:36 | 4x4 | 50 | 0.106 | 993 | 5.2 |

Moves count every single-layer quarter turn (inner slices included) as one move.
