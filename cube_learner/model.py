"""
The network: looks at a list of pieces (any length) and estimates moves left.

Each piece becomes a vector of 18 numbers (where it is, where it belongs, how it is
turned, what type it is). A small transformer lets pieces "look at" each other, then
the piece vectors are averaged and maxed into one summary, and a final layer turns
that into one number. Because nothing depends on how many pieces there are, the
same network works for the 2x2 (8 pieces) up to the 5x5 (98 pieces).
"""

import torch
import torch.nn as nn

class ValueNet(nn.Module):
    def __init__(self, d=96, layers=3, heads=4):
        import os
        d = int(os.environ.get("D_MODEL", d)); layers = int(os.environ.get("LAYERS", layers))
        super().__init__()
        self.d, self.layers, self.heads = d, layers, heads
        self.embed = nn.Sequential(nn.Linear(18, d), nn.ReLU(), nn.Linear(d, d))
        layer = nn.TransformerEncoderLayer(d, heads, dim_feedforward=2 * d, dropout=0.0,
                                           batch_first=True, norm_first=True)
        self.body = nn.TransformerEncoder(layer, layers)
        self.size = nn.Linear(1, 2 * d)                     # tells the head which cube size this is
        self.head = nn.Sequential(nn.Linear(2 * d, 2 * d), nn.ReLU(), nn.Linear(2 * d, 1))

    def forward(self, x, n):
        """x: (batch, pieces, 18); n: cube size. Returns estimated moves left, >= 0."""
        h = self.body(self.embed(x))
        pooled = torch.cat([h.mean(1), h.amax(1)], 1)
        pooled = pooled + self.size(torch.full((len(x), 1), n / 5.0))
        return nn.functional.softplus(self.head(pooled)).squeeze(1)
