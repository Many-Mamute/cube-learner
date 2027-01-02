# Cube learner progress

Updated 2027-01-02 13:19 UTC. Several variants train side by side; tap a name for its details.

| Variant | Settings | Learning | Depth reached | Steps | Hours | Latest test |
|---|---|---|---|---|---|---|
| [big](progress/big.md) | PAUSED 27 Dec (replaced by mlp-improved) - width 160, layers 4, improved | 4x4 | 2x2: 14/14 · 3x3: 30/30 · 4x4: 22/50 | 458,650 | 190.4 | 4x4 0/1 solved |
| [main](progress/main.md) | PAUSED 30 Dec (3x3 first) - width 96, layers 3, reuse 4, improved targets/curriculum | 4x4 | 2x2: 14/14 · 3x3: 30/30 · 4x4: 50/50 | 1,265,500 | 264.2 | 4x4 0/2 solved |
| [mlp](progress/mlp.md) | PAUSED 30 Dec (3x3 first) - plain network, width 512, blocks 2, reuse 4 | 4x4 | 2x2: 14/14 · 3x3: 30/30 · 4x4: 50/50 | 9,856,746 | 234.6 | 4x4 0/10 solved |
| [mlp-centres](progress/mlp-centres.md) | plain network, width 512, blocks 2, reuse 4, same-coloured centres interchangeable | 3x3 | 2x2: 14/14 · 3x3: 30/30 | 6,384,838 | 118.1 | 3x3 10/10 solved |
| [mlp-improved](progress/mlp-improved.md) | PAUSED 30 Dec (3x3 first) - plain network, width 512, blocks 2, reuse 4, improved targets/curriculum | 4x4 | 2x2: 14/14 · 3x3: 30/30 · 4x4: 50/50 | 9,588,750 | 233.8 | 4x4 0/2 solved |
| [optimal3](progress/optimal3.md) | 3x3 only, aims for optimal: walk-length answers, no centre twists, outer quarter turns, width 512, blocks 2 | 3x3 | 3x3 only, walks of 1 to 26 moves | 3,630,950 | 69.8 | 3x3 41/41 solved, at most 2.10 moves above optimal |
| [optimal3-moves](progress/optimal3-moves.md) | 3x3 only, one look scores all 12 moves, learns from optimal3, body 1000-512, blocks 2 | 3x3 | 3x3 only, walks of 4 to 26 moves | 474,840 | 16.5 | 3x3 100/100 solved, at most 1.54 moves above optimal |
| [optimal3-wide](progress/optimal3-wide.md) | 3x3 only, aims for optimal: walk-length answers, no centre twists, outer quarter turns, width 1024, blocks 2 | 3x3 | 3x3 only, walks of 1 to 26 moves | 1,074,940 | 69.3 | 3x3 10/10 solved, at most 2.20 moves above optimal |
| [reuse8](progress/reuse8.md) | width 96, layers 3, reuse 8 | 3x3 | 2x2: 14/14 · 3x3: 30/30 · 4x4: 50/50 | 2,870,250 | 331.8 | 3x3 10/10 solved |
