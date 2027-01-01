"""Any N x N x N cube as 24-slot families. Every sticker (corner, middle edge) or piece (wing, centre) is a point in space;
the 24 rotations of a cube carry it through 24 slots = one family. state[slot] = which home slot's piece sits there.
Every move, for every N, is one fixed rearrangement of the slots (a fixed rotation of the map)."""
import numpy as np, itertools
def rots():
    out=[]
    for p in itertools.permutations(range(3)):
        for sg in itertools.product((1,-1),repeat=3):
            m=np.zeros((3,3),int)
            for i in range(3): m[i,p[i]]=sg[i]
            out.append(m)
    out.sort(key=lambda m:(round(np.linalg.det(m))<0, not (m==np.eye(3)).all()))
    return np.array(out)                       # first 24 proper, identity first, then 24 mirrors
H48=rots()
class NCube:
    def __init__(s,N,mid=True):
        """mid: are turns of the exact middle layer (odd N) allowed"""
        k=s.k=N-1; s.N=N; co=list(range(-k,k+1,2)); fam={}
        for p in itertools.product(co,repeat=3):
            out=[a for a in range(3) if abs(p[a])==k]
            if not out: continue
            kind=len(out); inner=sorted(abs(p[a]) for a in range(3) if a not in out)
            if kind==1 and inner==[0,0]: continue                    # face centres: fixed (see below)
            sts=out if (kind==3 or (kind==2 and inner==[0])) else [None]
            for a in sts:
                q=np.array(p,float)
                if a is not None: q[a]+=np.sign(q[a])*.5           # sticker point, nudged outwards
                fam.setdefault((('wing' if kind==2 else 'centre') if a is None else ('corner' if kind==3 else 'midge'),tuple(inner)),[]).append((q,np.array(p)))
        s.fams=[]; pts=[]; cub=[]
        for (nm,inner),l in sorted(fam.items(),key=lambda t:(['corner','midge','wing','centre'].index(t[0][0]),t[0][1])):
            left=list(range(len(l))); key={tuple(q):i for i,(q,_) in enumerate(l)}
            while left:                                              # split into orbits of the 24 rotations (obliques: two)
                q0=l[left[0]][0]; orb=[]
                for h in H48[:24]:
                    i=key[tuple(h@q0)]
                    if i not in orb: orb.append(i)
                assert len(orb)==24
                s.fams.append((nm,inner)); pts+=[l[i][0] for i in orb]; cub+=[l[i][1] for i in orb]; left=[i for i in left if i not in orb]
        s.pts=np.array(pts); s.cub=np.array(cub); s.S=len(pts); s.F=len(s.fams); s.index={tuple(q):i for i,q in enumerate(s.pts)}
        # colour classes for centres: 4 look-alikes per face
        s.label=np.arange(s.S)%24
        for f,(nm,_) in enumerate(s.fams):
            if nm=='centre':
                face=np.array([2*a+(p[a]<0) for p in s.cub[f*24:f*24+24] for a in range(3) if abs(p[a])==k]); s.label[f*24:f*24+24]=face
        # moves. A layer holding the reference (even N: one corner; odd N: the face centres' middle layer) is done as all OTHER layers turning back.
        s.moves=[]; perms=[]
        for ax in range(3):
            n=np.eye(3,dtype=int)[ax]
            q=next(h for h in H48[1:24] if (h@n==n).all() and (h@h@h@h==np.eye(3)).all() and not (h@h==np.eye(3)).all())
            for h in co:
                if N%2 and h==0 and not mid: continue
                for d,r in enumerate((q,q.T)):
                    ref=(h==0) if N%2 else (h==-k)
                    sel=(s.cub[:,ax]==h)
                    if ref: sel=~sel; r=r.T
                    perm=np.arange(s.S)
                    for i in np.flatnonzero(sel): perm[s.index[tuple(r@s.pts[i])]]=i     # new[slot]=old[perm[slot]]
                    perms.append(perm); s.moves.append((ax,(k-h)//2,d))
        s.perm=np.array(perms); s.M=len(perms); s.inv=np.array([m^1 for m in range(s.M)])
        s.solved=s.label.copy()
        s.names=[f"{'XYZ'[a]}{l}{'+-'[d]}" for a,l,d in s.moves]
    def sym(s):
        """48 rotations/mirrors as slot maps: g[h][slot] = where slot goes"""
        return np.array([[s.index[tuple(h@p)] for p in s.pts] for h in H48])
if __name__=='__main__':
    import math
    for N in range(2,10):
        c=NCube(N); print(N,'families',c.F,'slots',c.S,'moves',c.M,sorted(set(f[0] for f in c.fams)))
    # checks: BFS counts on 2x2 and 3x3 against known numbers
    for N,mid,known in ((2,True,[1,6,27,120,534]),(3,False,[1,12,114,1068,10011])):
        c=NCube(N,mid); fr={tuple(c.solved)}; seen=set(fr); out=[1]
        for _ in range(4):
            fr={tuple(np.array(x)[p]) for x in fr for p in c.perm}-seen; seen|=fr; out.append(len(fr))
        print(N,out,out==known)
