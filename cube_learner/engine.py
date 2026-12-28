"""
Cube engine for any size N, working on whole batches of cubes at once (numpy).

A cube is a list of PIECES (corners, edges, centres). Each piece has:
  pos[b, p]  - where it is now (3 integers, from -k to k in steps of 2, k = N-1)
  rot[b, p]  - how it is turned: an index into the 24 rotations of a cube
A move turns one layer: every piece in it gets the same rotation applied to its
position and its turn. Because this is the same idea for every N, the 2x2, 3x3,
4x4 and 5x5 all use this one engine.

Whole-cube rotations are not moves. After every move the cube is turned back to a
standard orientation (normalised) using a reference piece, so a rotated cube counts
as the same position (as in the 4x4/5x5 tests in chat).
"""

import numpy as np
from itertools import product

# ---------------------------------------------------------------- the 24 rotations
def _rotations():
    X = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]])
    Y = np.array([[0, 0, -1], [0, 1, 0], [1, 0, 0]])
    found = [np.eye(3, dtype=int)]
    for r in found:
        for g in (X, Y):
            nr = g @ r
            if not any((nr == f).all() for f in found):
                found.append(nr)
    return np.array(found)

ROT = _rotations()                                    # (24, 3, 3)
_key = {tuple(r.ravel()): i for i, r in enumerate(ROT)}
MUL = np.array([[_key[tuple((ROT[a] @ ROT[b]).ravel())] for b in range(24)] for a in range(24)], dtype=np.int8)
INV = np.array([_key[tuple(ROT[a].T.ravel())] for a in range(24)], dtype=np.int8)
NORMALS = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]])
# FIXES[r, n]: does rotation r leave normal n pointing the same way?
FIXES = np.array([[(ROT[r] @ NORMALS[n] == NORMALS[n]).all() for n in range(6)] + [True] for r in range(24)])

def _axis_rotation(axis):
    """Quarter turn, clockwise seen from the + side of the axis."""
    n = np.zeros(3, dtype=int); n[axis] = 1
    m = np.zeros((3, 3), dtype=int)
    for j in range(3):
        v = np.zeros(3, dtype=int); v[j] = 1
        c = np.cross(n, v); d = n @ v
        m[:, j] = -c + n * d
    return _key[tuple(m.ravel())]

class Cube:
    def __init__(self, n, same_centres=False):
        """same_centres: treat centres of the same colour as interchangeable, as they are on a real cube.
        Every cube is then stored in one standard labelling (see relabel_centres), so two cubes that
        look the same ARE the same to the network, to the search's duplicate check and to training."""
        self.n, self.same_centres = n, same_centres
        k = self.k = n - 1
        coords = range(-k, k + 1, 2)
        self.home = np.array([p for p in product(coords, repeat=3) if max(abs(x) for x in p) == k], dtype=np.int8)
        P = self.P = len(self.home)
        # normals of each piece's stickers (padded with 6 = "no sticker")
        self.normals = np.full((P, 3), 6, dtype=np.int8)
        for i, p in enumerate(self.home):
            j = 0
            for ax in range(3):
                if abs(p[ax]) == k:
                    self.normals[i, j] = 2 * ax + (0 if p[ax] > 0 else 1); j += 1
        self.kind = (self.normals != 6).sum(1)                      # 3 corner, 2 edge, 1 centre
        # moves: every layer of every axis, both directions
        self.moves = []                                              # (axis, layer height, rotation index)
        for axis in range(3):
            q = _axis_rotation(axis)
            for h in coords:
                self.moves += [(axis, h, q), (axis, h, int(INV[q]))]
        self.M = len(self.moves)
        # reference piece for normalising: DBL corner (even N) or the U centre (odd N)
        ref = (-k, -k, -k) if n % 2 == 0 else (0, k, 0)
        self.ref = int(np.flatnonzero((self.home == np.array(ref)).all(1))[0])
        if same_centres:
            self._setup_centres()
        self.features_static = np.concatenate([self.home / k, np.eye(3)[self.kind - 1]], 1).astype(np.float32)

    # ---------------------------------------------------------------- same-coloured centres
    def _slot(self, pos):
        """Position -> one number (its place in a side x side x side box)."""
        p = pos.astype(np.int64) + self.k; side = 2 * self.k + 1
        return (p[..., 0] * side + p[..., 1]) * side + p[..., 2]

    def _setup_centres(self):
        self.cent = np.flatnonzero(self.kind == 1)
        home, C = self.home[self.cent], len(self.cent)
        self.centre_at = np.full((2 * self.k + 1) ** 3, -1); self.centre_at[self._slot(home)] = np.arange(C)
        # centre_rot[i, j]: a rotation that carries centre i's home to centre j's home (0 when i == j)
        self.centre_rot = np.zeros((C, C), dtype=np.int8)
        for r in range(23, -1, -1):                                  # downwards, so that rotation 0 wins
            j = self.centre_at[self._slot(home @ ROT[r].T)]
            self.centre_rot[np.arange(C), j] = r
        # centres that can swap places: same colour and same distance from the middle of the face
        face = self.normals[self.cent, 0]
        kinds = {}
        for i in range(C):
            kinds.setdefault((int(face[i]), tuple(sorted(np.abs(home[i])))), []).append(i)
        self.centre_groups = [np.array(g) for g in kinds.values() if len(g) > 1]
        self.group_of = np.full(C, -1)
        for i, g in enumerate(self.centre_groups):
            self.group_of[g] = i
        if self.n % 2:
            # odd N: hold the cube by where its middle U and F centres point, not by the U centre's spin
            U, F = NORMALS[2], NORMALS[4]
            self.ref_f = int(np.flatnonzero((self.home == F * self.k).all(1))[0])
            self.hold = np.zeros((24, 24), dtype=np.int8)
            for a in range(24):
                for b in range(24):
                    hit = np.flatnonzero((ROT @ U == ROT[a] @ U).all(1) & (ROT @ F == ROT[b] @ F).all(1))
                    self.hold[a, b] = hit[0] if len(hit) else 0

    def relabel_centres(self, pos, rot):
        """Rename same-coloured centres into one standard labelling: a centre slot that shows its own colour
        holds its own piece; the rest are paired off in a fixed order. Changes no sticker."""
        at = self.centre_at[self._slot(pos[:, self.cent])]           # (B, C): slot each centre is in
        colour = np.empty_like(at); np.put_along_axis(colour, at, np.broadcast_to(self.group_of, at.shape), 1)
        new = np.broadcast_to(np.arange(at.shape[1]), at.shape).copy()
        b, slot = np.nonzero(colour != self.group_of)                # slots showing another colour
        if len(b):
            # wrong slots sorted by the colour they show, and missing pieces sorted by their colour, pair up
            show, own = colour[b, slot], self.group_of[slot]
            i, j = np.lexsort((slot, show, b)), np.lexsort((slot, own, b))
            new[b[j], slot[j]] = slot[i]
        pos, rot = pos.copy(), rot.copy()
        pos[:, self.cent] = self.home[self.cent][new]
        rot[:, self.cent] = self.centre_rot[np.arange(at.shape[1]), new]
        return pos, rot

    # ---------------------------------------------------------------- batches
    def solved(self, b):
        return (np.broadcast_to(self.home, (b, self.P, 3)).copy(), np.zeros((b, self.P), dtype=np.int8))

    def apply(self, pos, rot, m):
        """Apply move m (int, or one move per cube as an array) to a batch, then normalise."""
        pos, rot = pos.copy(), rot.copy()
        if np.isscalar(m) or np.ndim(m) == 0:
            m = np.full(len(pos), int(m))
        axis = np.array([self.moves[i][0] for i in m])
        h = np.array([self.moves[i][1] for i in m])
        q = np.array([self.moves[i][2] for i in m])
        mask = pos[np.arange(len(pos))[:, None], np.arange(self.P)[None, :], axis[:, None]] == h[:, None]
        R = ROT[q]                                                   # (B, 3, 3)
        newpos = np.einsum("bij,bpj->bpi", R, pos.astype(np.int64)).astype(np.int8)
        pos = np.where(mask[..., None], newpos, pos)
        rot = np.where(mask, MUL[q[:, None], rot], rot)
        return self.normalise(pos, rot)

    def normalise(self, pos, rot):
        if self.same_centres and self.n % 2:
            r = INV[self.hold[rot[:, self.ref], rot[:, self.ref_f]]]
        else:
            r = INV[rot[:, self.ref]]
        R = ROT[r]
        pos = np.einsum("bij,bpj->bpi", R, pos.astype(np.int64)).astype(np.int8)
        rot = MUL[r[:, None], rot]
        return self.relabel_centres(pos, rot) if self.same_centres else (pos, rot)

    def is_solved(self, pos, rot):
        """Solved = every sticker points the way it did on the solved cube."""
        f = FIXES[rot[:, :, None], self.normals[None, :, :]]          # (B, P, 3)
        return f.all((1, 2))

    def scramble(self, b, depth, rng):
        """b cubes, each scrambled by its own number of random moves (array `depth`)."""
        pos, rot = self.solved(b)
        for step in range(int(depth.max())):
            m = rng.integers(0, self.M, b)
            npos, nrot = self.apply(pos, rot, m)
            act = depth > step
            pos = np.where(act[:, None, None], npos, pos); rot = np.where(act[:, None], nrot, rot)
        return pos, rot

    def neighbours(self, pos, rot):
        """Every cube one move away: arrays of shape (B*M, ...), cube-major."""
        B = len(pos)
        P = np.repeat(pos, self.M, 0); R = np.repeat(rot, self.M, 0)
        return self.apply(P, R, np.tile(np.arange(self.M), B))

    def features(self, pos, rot):
        """Network input: per piece [where it is, where it belongs, its rotation (9), its type (3)]."""
        B = len(pos)
        f = np.empty((B, self.P, 18), dtype=np.float32)
        f[..., 0:3] = pos / self.k
        f[..., 3:6] = self.features_static[None, :, 0:3]
        f[..., 6:15] = ROT[rot].reshape(B, self.P, 9)
        f[..., 15:18] = self.features_static[None, :, 3:6]
        return f

    def key(self, pos, rot):
        """Bytes identifying each cube (for duplicate detection in search)."""
        return [p.tobytes() + r.tobytes() for p, r in zip(pos, rot)]

    def move_name(self, m):
        """SiGN-style: R = outer right layer, 2R = second layer from the right, ' = anticlockwise."""
        axis, h, q = self.moves[m]
        layer = (self.k - h) // 2
        d = "" if m % 2 == 0 else "'"
        return f"{layer + 1 if layer else ''}{'RUF'[axis]}{d}"

    def move_index(self, name):
        return [self.move_name(m) for m in range(self.M)].index(name)
