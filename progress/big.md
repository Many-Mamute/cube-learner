# Cube learner progress: variant `big`

**Paused on 27 Dec**, replaced by `mlp-improved`. Model kept on branch `models-big`.

Updated 2026-12-27 14:38 UTC · run 43 · 458,650 training steps · 190.4 h of training

**Now learning: 4x4**

| Size | Scramble depth reached | Cap | Time at cap (needs 3 h) |
|---|---|---|---|
| 2x2 | ██████████ 14 | 14 | 3.1 h |
| 3x3 | ██████████ 30 | 30 | 36.2 h |
| 4x4 | ████░░░░░░ 22 | 50 | 0.0 h |
| 5x5 | ░░░░░░░░░░ 1 | 70 | 0.0 h |

## Mastery exams

To move up: 99/100 random cubes solved, and solutions no longer getting shorter over 3 exams at least 12 training hours apart. An exam stops early at 2 misses.

| When (UTC) | Size | Solved | Avg moves | Passed |
|---|---|---|---|---|
| 12-25 05:53 | 3x3 | 100/100 | 30.4 | yes |
| 12-24 04:46 | 3x3 | 100/100 | 30.1 | yes |
| 12-23 01:12 | 3x3 | 100/100 | 30.1 | yes |

## Tests on fully random cubes (A* on the 2x2, beam search on bigger cubes)

| When (UTC) | Size | Solved | Avg moves | Avg optimal (2x2) | Avg positions searched |
|---|---|---|---|---|---|
| 12-27 12:36 | 4x4 | 0/1 | - | - | 1,628,721 |
| 12-27 12:10 | 3x3 | 1/1 | 31.0 | - | 424,371 |
| 12-27 12:06 | 2x2 | 100/100 | 10.8 | 10.8 | 1,910 |
| 12-26 12:37 | 4x4 | 0/1 | - | - | 1,611,441 |
| 12-26 12:12 | 3x3 | 2/2 | 33.5 | - | 464,287 |
| 12-26 12:06 | 2x2 | 100/100 | 10.8 | 10.8 | 1,899 |
| 12-26 06:44 | 4x4 | 0/1 | - | - | 1,605,831 |
| 12-26 06:13 | 3x3 | 1/1 | 41.0 | - | 581,515 |
| 12-26 06:08 | 2x2 | 100/100 | 10.9 | 10.8 | 1,910 |
| 12-25 18:53 | 4x4 | 0/1 | - | - | 1,628,964 |
| 12-25 18:12 | 3x3 | 1/1 | 27.0 | - | 365,767 |
| 12-25 18:08 | 2x2 | 100/100 | 10.9 | 10.8 | 1,915 |

## Training log (latest first)

| When (UTC) | Size | Depth K | Loss | Steps/min | Est. moves left, random cube |
|---|---|---|---|---|---|
| 12-27 14:32 | 4x4 | 22 | 0.189 | 18 | 17.4 |
| 12-27 14:18 | 4x4 | 22 | 0.207 | 19 | 17.3 |
| 12-27 14:05 | 4x4 | 22 | 0.208 | 19 | 17.5 |
| 12-27 13:52 | 4x4 | 22 | 0.206 | 18 | 17.5 |
| 12-27 13:38 | 4x4 | 22 | 0.204 | 18 | 17.5 |
| 12-27 13:25 | 4x4 | 22 | 0.214 | 18 | 17.5 |
| 12-27 13:11 | 4x4 | 22 | 0.202 | 18 | 17.4 |
| 12-27 12:57 | 4x4 | 22 | 0.218 | 19 | 17.3 |
| 12-27 12:44 | 4x4 | 22 | 0.198 | 12 | 17.4 |
| 12-27 12:01 | 4x4 | 22 | 0.200 | 32 | 17.5 |
| 12-27 11:53 | 4x4 | 22 | 0.193 | 32 | 17.4 |
| 12-27 11:45 | 4x4 | 22 | 0.218 | 32 | 17.6 |
| 12-27 11:37 | 4x4 | 22 | 0.171 | 32 | 17.3 |
| 12-27 11:30 | 4x4 | 22 | 0.216 | 32 | 17.3 |
| 12-27 11:22 | 4x4 | 22 | 0.197 | 33 | 17.5 |

Moves count every single-layer quarter turn (inner slices included) as one move.
