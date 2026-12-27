# Cube learner progress: variant `mlp-improved`

Updated 2026-12-27 21:16 UTC · run 47 · 7,187,000 training steps · 171.8 h of training

**Now learning: 4x4**

| Size | Scramble depth reached | Cap | Time at cap (needs 3 h) |
|---|---|---|---|
| 2x2 | ██████████ 14 | 14 | 3.5 h |
| 3x3 | ██████████ 30 | 30 | 27.0 h |
| 4x4 | ██████████ 50 | 50 | 4.0 h |
| 5x5 | ░░░░░░░░░░ 1 | 70 | 0.0 h |

## Mastery exams

To move up: 99/100 random cubes solved, and solutions no longer getting shorter over 3 exams at least 12 training hours apart. An exam stops early at 2 misses.

| When (UTC) | Size | Solved | Avg moves | Passed |
|---|---|---|---|---|
| 12-27 19:33 | 4x4 | 0/2 | - | no |
| 12-24 18:00 | 3x3 | 100/100 | 30.5 | yes |
| 12-23 18:52 | 3x3 | 99/100 | 31.3 | yes |
| 12-22 18:36 | 3x3 | 99/100 | 30.1 | yes |

## Tests on fully random cubes (A* on the 2x2, beam search on bigger cubes)

| When (UTC) | Size | Solved | Avg moves | Avg optimal (2x2) | Avg positions searched |
|---|---|---|---|---|---|
| 12-27 19:33 | 4x4 | 0/2 | - | - | 1,630,977 |
| 12-27 18:15 | 4x4 | 0/10 | - | - | 1,630,731 |
| 12-27 18:09 | 3x3 | 28/28 | 30.2 | - | 408,007 |
| 12-27 18:06 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-27 14:06 | 4x4 | 0/2 | - | - | 1,592,157 |
| 12-27 11:53 | 4x4 | 0/10 | - | - | 1,617,690 |
| 12-27 11:45 | 3x3 | 3/9 | 32.0 | - | 977,133 |
| 12-27 11:42 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-27 06:21 | 4x4 | 0/10 | - | - | 1,641,227 |
| 12-27 06:09 | 3x3 | 0/5 | - | - | 1,269,694 |
| 12-27 06:06 | 2x2 | 100/100 | 10.8 | 10.8 | 1,889 |
| 12-27 05:23 | 4x4 | 0/10 | - | - | 1,654,251 |

## Training log (latest first)

| When (UTC) | Size | Depth K | Loss | Steps/min | Est. moves left, random cube |
|---|---|---|---|---|---|
| 12-27 21:16 | 4x4 | 50 | 0.149 | 624 | 17.8 |
| 12-27 21:16 | 4x4 | 50 | 0.165 | 649 | 17.8 |
| 12-27 21:15 | 4x4 | 50 | 0.154 | 624 | 17.8 |
| 12-27 21:15 | 4x4 | 50 | 0.166 | 636 | 17.9 |
| 12-27 21:15 | 4x4 | 50 | 0.152 | 671 | 17.7 |
| 12-27 21:14 | 4x4 | 50 | 0.170 | 693 | 17.7 |
| 12-27 21:14 | 4x4 | 50 | 0.169 | 693 | 17.6 |
| 12-27 21:13 | 4x4 | 50 | 0.155 | 686 | 17.1 |
| 12-27 21:13 | 4x4 | 50 | 0.145 | 706 | 17.6 |
| 12-27 21:13 | 4x4 | 50 | 0.165 | 675 | 17.6 |
| 12-27 21:12 | 4x4 | 50 | 0.146 | 680 | 17.1 |
| 12-27 21:12 | 4x4 | 50 | 0.158 | 683 | 17.6 |
| 12-27 21:12 | 4x4 | 50 | 0.154 | 692 | 17.3 |
| 12-27 21:11 | 4x4 | 50 | 0.138 | 671 | 17.3 |
| 12-27 21:11 | 4x4 | 50 | 0.146 | 670 | 17.4 |

Moves count every single-layer quarter turn (inner slices included) as one move.
