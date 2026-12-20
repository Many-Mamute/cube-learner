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


class MLPNet(nn.Module):
    """Plain network (DeepCubeA style): width 512 trains ~10x more steps/min than the transformer on CPU.
    Each size has its own input layer (pieces * 18 numbers, flattened in a fixed piece order);
    the hidden layers are shared by all sizes, so some skill carries over between sizes."""
    def __init__(self, width=512, blocks=2):
        import os
        width = int(os.environ.get("MLP_WIDTH", width)); blocks = int(os.environ.get("MLP_BLOCKS", blocks))
        super().__init__()
        self.d, self.layers, self.heads = width, blocks, 0
        self.inp = nn.ModuleDict({str(n): nn.Linear((n ** 3 - max(n - 2, 0) ** 3) * 18, width) for n in (2, 3, 4, 5)})
        self.blocks = nn.ModuleList(nn.Sequential(nn.Linear(width, width), nn.ReLU(), nn.Linear(width, width))
                                    for _ in range(blocks))
        self.out = nn.Linear(width, 1)

    def forward(self, x, n):
        h = torch.relu(self.inp[str(n)](x.flatten(1)))
        for b in self.blocks:
            h = torch.relu(h + b(h))                        # residual block
        return nn.functional.softplus(self.out(h)).squeeze(1)


def make_net():
    import os
    return MLPNet() if os.environ.get("ARCH") == "mlp" else ValueNet()
