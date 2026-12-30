"""
VERSION 4 - store each cube as a few integers, and move with lookup tables.

WHAT CHANGED FROM VERSION 3 (search for "V4"):
  Before, a cube was 54 stickers (24 on the 2x2), and every move copied all of them.
  Now a cube is described by its pieces ("cubies"), turned into a few numbers:
    cp  = which corner is in which corner slot      (0 .. 40,319)
    co  = how each corner is twisted                (0 .. 2,186)
    eA  = where the 6 edges UR UF UL UB FR FL are, and how they are flipped
    eB  = the same for the other 6 edges DR DF DL DB BR BL
  Each move is precomputed once for every value ("move tables"), so making a move
  is 4 table lookups instead of copying 54 stickers. The tables are built the first
  time the program runs and saved in ./tables, so later runs start instantly.

  The search itself (bidirectional BFS with the V3 pruning rules) is unchanged.
  Stickers are still used for reading a scan and for checking the answer.
"""

from itertools import product
from operator import itemgetter
from array import array
import os, time, math

# ======================================================= stickers (same as V1-V3)
def dot(a, b):   return a[0]*b[0] + a[1]*b[1] + a[2]*b[2]
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def rotate_cw(v, n):
    c, d = cross(n, v), dot(n, v)
    return (-c[0] + n[0]*d, -c[1] + n[1]*d, -c[2] + n[2]*d)

FACES = [("U", (0, 1, 0), (1, 0, 0), (0, 0, 1)),  ("D", (0,-1, 0), (1, 0, 0), (0, 0,-1)),
         ("F", (0, 0, 1), (1, 0, 0), (0,-1, 0)),  ("B", (0, 0,-1), (-1,0, 0), (0,-1, 0)),
         ("R", (1, 0, 0), (0, 0,-1), (0,-1, 0)),  ("L", (-1,0, 0), (0, 0, 1), (0,-1, 0))]
OPPOSITE = {0: 1, 1: 0, 2: 3, 3: 2, 4: 5, 5: 4}

class StickerCube:
    """The sticker model from V1-V3, kept for scans, scrambles and checking answers."""
    def __init__(self, n):
        self.n = n; k = n - 1
        self.stickers, self.index_of = [None] * (6*n*n), {}
        for f, (_, nrm, right, down) in enumerate(FACES):
            for p in product(range(-k, k+1, 2), repeat=3):
                if dot(p, nrm) == k:
                    i = f*n*n + (dot(p, down)+k)//2*n + (dot(p, right)+k)//2
                    self.stickers[i] = (p, nrm); self.index_of[(p, nrm)] = i
        self.moves = {}
        for f, (name, axis, _, _) in enumerate(FACES):
            perm = list(range(6*n*n))
            for i, (p, nrm) in enumerate(self.stickers):
                if dot(p, axis) == k:
                    perm[self.index_of[(rotate_cw(p, axis), rotate_cw(nrm, axis))]] = i
            p2 = [perm[perm[j]] for j in range(len(perm))]
            p3 = [perm[p2[j]] for j in range(len(perm))]
            for suf, pm in (("", perm), ("2", p2), ("'", p3)):
                self.moves[name + suf] = itemgetter(*pm)
    def apply_seq(self, state, seq):
        for m in seq.split():
            state = bytes(self.moves[m](state))
        return state
    def solved(self, colours="WYGBRO"):
        return bytes("".join(c * self.n * self.n for c in colours), "ascii")

# ======================================================= V4: pieces and slots
CORNER_NAMES = ["UFR", "UFL", "UBL", "UBR", "DFR", "DFL", "DBL", "DBR"]
EDGE_NAMES   = ["UR", "UF", "UL", "UB", "FR", "FL",       # group A (edges 0-5)
                "DR", "DF", "DL", "DB", "BR", "BL"]       # group B (edges 6-11)
FACE_INDEX = {name: i for i, (name, *_ ) in enumerate(FACES)}

def slot_stickers(sc, name):
    """Sticker indices of a slot, primary face first (U/D, else F/B).
    Corners then go clockwise round the corner, which makes twists add up to 0 mod 3."""
    k = sc.n - 1
    normals = [FACES[FACE_INDEX[c]][1] for c in name]
    pos = tuple(k * sum(nv[i] for nv in normals) for i in range(3))
    if len(name) == 3 and dot(cross(normals[0], normals[1]), normals[2]) < 0:
        normals = [normals[0], normals[2], normals[1]]      # put the other two in clockwise order
    return [sc.index_of[(pos, nv)] for nv in normals]

# ---- ranking helpers: turn an arrangement into a single number and back
FACT = [math.factorial(i) for i in range(13)]

def perm_rank(p):                       # permutation of 0..n-1 -> 0..n!-1 (Lehmer code)
    n, r = len(p), 0
    for i in range(n):
        r += sum(1 for j in range(i+1, n) if p[j] < p[i]) * FACT[n-1-i]
    return r

def perm_unrank(r, n):
    items, out = list(range(n)), []
    for i in range(n):
        q, r = divmod(r, FACT[n-1-i])
        out.append(items.pop(q))
    return out

P12_6 = FACT[12] // FACT[6]             # 665,280 ways to place 6 numbered edges in 12 slots

def pos6_rank(pos):                     # ordered slots of 6 edges -> 0..665,279
    free, r, mult = list(range(12)), 0, P12_6
    for p in pos:
        mult //= len(free)
        r += free.index(p) * mult
        free.remove(p)
    return r

def pos6_unrank(r):
    free, out, mult = list(range(12)), [], P12_6
    for _ in range(6):
        mult //= len(free)
        q, r = divmod(r, mult)
        out.append(free.pop(q))
    return out

class CubieModel:
    """V4: reads a sticker cube into numbers and builds the move tables."""
    MOVE_NAMES = [f + d for f in "UDFBRL" for d in ("", "'")]     # 12 quarter turns, index = 2*face + dir

    def __init__(self, n):
        self.sc = StickerCube(n)
        self.n = n
        self.corner_slots = [slot_stickers(self.sc, c) for c in CORNER_NAMES]
        self.edge_slots = [slot_stickers(self.sc, e) for e in EDGE_NAMES] if n == 3 else []
        # Each move, written as a cube state: read it off a solved cube that had the move applied.
        solved = self.sc.solved()
        self.move_cubies = [self.read(self.sc.apply_seq(solved, m), solved) for m in self.MOVE_NAMES]
        self.build_tables()

    # ---- stickers -> pieces
    def read(self, state, goal):
        """Returns (corner perm, corner twists, edge perm, edge flips): which piece is in
        each slot and how it is turned, compared with the solved cube `goal`."""
        def pieces(slots):
            home = {frozenset(goal[i] for i in s): idx for idx, s in enumerate(slots)}
            perm, ori = [], []
            for s in slots:
                colours = [state[i] for i in s]
                piece = home[frozenset(colours)]
                perm.append(piece)
                ori.append(colours.index(goal[slots[piece][0]]))   # where its primary colour sits
            return perm, ori
        cp, co = pieces(self.corner_slots)
        ep, eo = pieces(self.edge_slots) if self.n == 3 else ([], [])
        return cp, co, ep, eo

    def coords(self, state, goal):
        """Stickers -> the numbers the search uses."""
        cp, co, ep, eo = self.read(state, goal)
        c = (perm_rank(cp), sum(co[i] * 3**i for i in range(7)))
        if self.n == 2:
            return c
        where = {piece: slot for slot, piece in enumerate(ep)}
        flip = {piece: eo[slot] for slot, piece in enumerate(ep)}
        eA = pos6_rank([where[e] for e in range(6)]) * 64 + sum(flip[e] << e for e in range(6))
        eB = pos6_rank([where[e] for e in range(6, 12)]) * 64 + sum(flip[e] << (e-6) for e in range(6, 12))
        return c + (eA, eB)

    # ---- move tables
    def build_tables(self):
        os.makedirs("tables", exist_ok=True)
        path = "tables/move_tables.bin"
        if os.path.exists(path):
            with open(path, "rb") as f:
                self.cp_move, self.co_move, self.pos_move, self.flip_move = (array("i") for _ in range(4))
                for a, size in ((self.cp_move, 40320*12), (self.co_move, 2187*12),
                                (self.pos_move, P12_6*12), (self.flip_move, P12_6*12)):
                    a.fromfile(f, size)
            return
        t0 = time.time()
        # A move as a state: piece mp[i] goes INTO slot i, and gets turned by mo[i].
        self.cp_move, self.co_move = array("i"), array("i")
        for r in range(40320):
            p = perm_unrank(r, 8)
            for m in range(12):
                mp = self.move_cubies[m][0]
                self.cp_move.append(perm_rank([p[mp[i]] for i in range(8)]))
        for r in range(2187):
            o = [(r // 3**i) % 3 for i in range(7)]
            o.append((-sum(o)) % 3)                             # the 8th twist is fixed by the others
            for m in range(12):
                mp, mo = self.move_cubies[m][0], self.move_cubies[m][1]
                new = [(o[mp[i]] + mo[i]) % 3 for i in range(8)]
                self.co_move.append(sum(new[i] * 3**i for i in range(7)))
        # Edges: a table for where 6 edges go, and a 6-bit mask of which of them get flipped.
        self.pos_move, self.flip_move = array("i"), array("i")
        edge_dest = []                                          # slot s -> slot it moves to, and flip
        for m in range(12):
            mp, mo = self.move_cubies[m][2], self.move_cubies[m][3]
            dest = [0]*12; fl = [0]*12
            for i in range(12):
                dest[mp[i]] = i; fl[mp[i]] = mo[i]
            edge_dest.append((dest, fl))
        for r in range(P12_6):
            pos = pos6_unrank(r)
            for dest, fl in edge_dest:
                self.pos_move.append(pos6_rank([dest[p] for p in pos]))
                self.flip_move.append(sum(fl[p] << e for e, p in enumerate(pos)))
        with open(path, "wb") as f:
            for a in (self.cp_move, self.co_move, self.pos_move, self.flip_move):
                a.tofile(f)
        print(f"  (built move tables in {time.time()-t0:.0f}s, saved to {path})")

    def step(self, state, m):
        """V4: one move = a few table lookups."""
        cp, co = self.cp_move[state[0]*12 + m], self.co_move[state[1]*12 + m]
        if self.n == 2:
            return (cp, co)
        a, b = state[2], state[3]
        a = self.pos_move[(a >> 6)*12 + m] * 64 + ((a & 63) ^ self.flip_move[(a >> 6)*12 + m])
        b = self.pos_move[(b >> 6)*12 + m] * 64 + ((b & 63) ^ self.flip_move[(b >> 6)*12 + m])
        return (cp, co, a, b)

# ======================================================= search (V3 rules, V4 states)
def goal_for(sc, state):
    """Same as V1-V3: the solved cube this scan should end up as."""
    nn = sc.n * sc.n
    if sc.n % 2 == 1:
        return bytes(b for f in range(6) for b in [state[f*nn + nn//2]] * nn)
    corners = {}
    for i, (p, _) in enumerate(sc.stickers):
        corners.setdefault(p, set()).add(state[i])
    colours = {c for s in corners.values() for c in s}
    def opposite(c):
        (o,) = colours - set().union(*(s for s in corners.values() if c in s))
        return o
    dbl = (-1, -1, -1)
    d, b, l = (state[sc.index_of[(dbl, FACES[f][1])]] for f in (1, 3, 5))
    return bytes(c for c in [opposite(d), d, opposite(b), b, opposite(l), l] for _ in range(nn))

def allowed(model, last, before, m):
    """The V1-V3 pruning rules, written with move numbers (m = 2*face + direction)."""
    if last is None:
        return True
    face, last_face = m >> 1, last >> 1
    if m == last ^ 1:                           # undoing the last move
        return False
    if m == last and (m & 1 or m == before):    # U' U', or a third U
        return False
    if OPPOSITE[face] == last_face and face < last_face:
        return False
    return True

def solve(model, scanned):
    goal = goal_for(model.sc, scanned)
    start, target = model.coords(scanned, goal), model.coords(goal, goal)
    moves = [m for m in range(12) if model.n == 3 or "URF"[0:3].find("UDFBRL"[m >> 1]) >= 0]
    if start == target:
        return [], 0, 0
    seen = [{start: (None, None, 0, None, None)}, {target: (None, None, 0, None, None)}]
    frontier, tried = [[start], [target]], 0
    while True:
        side = 0 if len(frontier[0]) <= len(frontier[1]) else 1
        mine, other = seen[side], seen[1 - side]
        nxt, meetings = [], []
        for s in frontier[side]:
            _, _, depth, last, before = mine[s]
            for m in moves:
                if not allowed(model, last, before, m):
                    continue
                tried += 1
                t = model.step(s, m)
                if t in mine:
                    continue
                mine[t] = (s, m, depth + 1, m, last)
                nxt.append(t)
                if t in other:
                    meetings.append(t)
        if meetings:
            best = min(meetings, key=lambda t: seen[0][t][2] + seen[1][t][2])
            path = []
            s = best
            while seen[0][s][0] is not None:
                path.insert(0, model.MOVE_NAMES[seen[0][s][1]]); s = seen[0][s][0]
            s = best
            while seen[1][s][0] is not None:
                path.append(model.MOVE_NAMES[seen[1][s][1] ^ 1]); s = seen[1][s][0]
            return path, tried, len(seen[0]) + len(seen[1])
        frontier[side] = nxt

# ======================================================= demo
TESTS = ["2x2: R U2 F' D L2 B U' R2 F D' L",
         "2x2: F R2 U' R F2 U R' F' U2 R",
         "3x3: R U2 F' L D2 B R'",
         "3x3: F R U' L2 D B' R",
         "3x3: R2 U F' L D' B2 R U'"]

if __name__ == "__main__":
    t0 = time.time()
    models = {"2x2": CubieModel(2), "3x3": CubieModel(3)}
    print(f"setup: {time.time()-t0:.1f}s")
    for test in TESTS:
        size, scramble = test.split(": ")
        model = models[size]
        scanned = model.sc.apply_seq(model.sc.solved(), scramble)
        t0 = time.time()
        sol, tried, stored = solve(model, scanned)
        secs = time.time() - t0
        assert model.sc.apply_seq(scanned, " ".join(sol)) == goal_for(model.sc, scanned)
        print(f"{test}\n  {len(sol)} quarter turns, {tried:>10,} moves tried, "
              f"{stored:>9,} positions stored, {secs:.2f}s   {' '.join(sol)}")
