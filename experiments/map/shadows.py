"""SHADOWS (the medical-scan idea). One exact table holds how far 6 chosen edges are from home when everything else is ignored.
Looking at the cube from different sides (48 turns/mirrors) gives the distance of other groups of 6 edges out of the same table.
Every shadow is a true lower limit of the real distance; the network gets all of them as extra inputs and can combine them."""
import numpy as np, torch
from cubes import H48
from glue import CWROT
class Shadows:
    def __init__(s,env,views=12,seed=0):
        """env: uni.Env(3,outer=True), all families kept"""
        pts=env.pts[24:48]; idx={tuple(q):i for i,q in enumerate(pts)}; snap=np.where(np.abs(pts)<.1,0,np.sign(pts)).astype(int)     # edge stickers, and the piece each belongs to
        mv=[]
        for ax in range(3):
            for h in (1,-1):
                for r in (CWROT[ax],CWROT[ax].T):
                    to=np.arange(24)
                    for i in np.flatnonzero(snap[:,ax]==h): to[i]=idx[tuple(r@pts[i])]
                    mv.append(to)
        pieces=sorted({tuple(p) for p in snap}); ref={p:min(i for i in range(24) if tuple(snap[i])==p) for p in pieces}; A=np.array([[idx[tuple(h@p)] for p in pts] for h in H48])
        g=np.random.default_rng(seed); best=None
        for _ in range(300):       # a group of 6 edges whose turned copies are as different as possible
            E=sorted(g.choice(12,6,replace=False)); st=[ref[pieces[e]] for e in E]; sets={}
            for v in range(48): sets.setdefault(frozenset(tuple(snap[A[v][a]]) for a in st),v)
            if best is None or len(sets)>len(best[1]): best=(st,sets)
        st,sets=best; vs=list(sets.values()); s.sets=len(sets); cnt={p:0 for p in pieces}; pick=[]
        while len(pick)<views:     # every edge should show up equally often
            v=min((v for v in vs if v not in pick),key=lambda v:(sum(cnt[tuple(snap[A[v][a]])] for a in st),v)); pick.append(v)
            for a in st: cnt[tuple(snap[A[v][a]])]+=1
        s.cover=sorted(cnt.values())
        # exact distances by walking outwards from home
        n3=24**3; tr=np.array(mv); d=np.array(np.unravel_index(np.arange(n3),(24,)*3)); m3=torch.tensor(np.array([t[d[0]]*576+t[d[1]]*24+t[d[2]] for t in tr])); T=torch.full((24**6,),255,dtype=torch.uint8); home=0
        for a in st: home=home*24+a
        fr=torch.tensor([home]); T[fr]=0; s.ar=[1]; k=0
        while len(fr):
            k+=1; new=[]
            for m in range(12):
                for f in fr.split(4000000):
                    y=m3[m][f//n3]*n3+m3[m][f%n3]; y=y[T[y]==255]; T[y]=k; new.append(y)
            fr=torch.cat(new) if k<4 else None
            fr=torch.unique(fr) if k<4 else (T==k).nonzero()[:,0]; 
            if len(fr): s.ar.append(len(fr))
        s.T=T; s.V=views
        # how the cube is held: where the centres of two faces are
        cs=env.pts[48:54]; H=H48[:24]; s.face=torch.zeros(36,dtype=torch.long); lab=env.sol[48:54].long().numpy(); s.cs=slice(48,54)
        home_c={int(lab[i]):cs[i] for i in range(6)}; RI=np.array([[idx[tuple(h.T@p)] for p in pts] for h in H])
        for r,h in enumerate(H):
            sl=lambda q: next(i for i in range(6) if np.allclose(cs[i],q)); s.face[sl(h@home_c[0])*6+sl(h@home_c[2])]=r
        AI=np.argsort(A,1); s.lab=torch.tensor(np.array([[A[v][a] for a in st] for v in pick])).view(-1)                      # which sticker to look for
        s.dig=torch.tensor(np.array([AI[v][RI] for v in pick]))                                                               # view, holding, slot -> digit of the table
        s.inn=torch.zeros(views,24,dtype=torch.bool)                                                                          # which edge stickers belong to the group
        for q,v in enumerate(pick):
            own={tuple(snap[A[v][a]]) for a in st}; s.inn[q]=torch.tensor([tuple(p) in own for p in snap])
        s.pw=torch.tensor([24**(5-i) for i in range(6)]); s.vo=(torch.arange(views).repeat_interleave(6)*24*24)
    def __call__(s,x):
        """(n,views) exact distances of the edge groups"""
        n=len(x); c=x[:,s.cs].long(); r=s.face[(c==0).to(torch.uint8).argmax(1)*6+(c==2).to(torch.uint8).argmax(1)]
        e=x[:,24:48].long(); pos=torch.empty_like(e).scatter_(1,e,torch.arange(24).expand(n,24)); p=pos[:,s.lab]
        return s.T[(s.dig.view(-1)[p+s.vo+(r*24)[:,None]].view(n,s.V,6)*s.pw).sum(2)].long()
    def one(s,x,v):
        """(n,) exact distance of edge group v[i] in position i"""
        n=len(x); c=x[:,s.cs].long(); r=s.face[(c==0).to(torch.uint8).argmax(1)*6+(c==2).to(torch.uint8).argmax(1)]; e=x[:,24:48].long(); pos=torch.empty_like(e).scatter_(1,e,torch.arange(24).expand(n,24))
        return s.T[(s.dig[v,r].gather(1,pos.gather(1,s.lab.view(s.V,6)[v]))*s.pw).sum(1)].long()
if __name__=='__main__':
    import time
    from uni import Env
    torch.manual_seed(0); t=time.time(); env=Env(3,outer=True); S=Shadows(env); print('table',sum(S.ar),'positions, by distance',S.ar,'seconds',round(time.time()-t),'different groups',S.sets,'how often each edge is seen',S.cover)
    print('solved cube all 0:',bool((S(env.sol[None])==0).all()))
    x,tt,_,_=env.walk(2000,26); d=S(x); print('never above the scramble length:',bool((d<=tt[:,None]).all()),' mean shadow',d.float().mean().item(),' best shadow at 26 moves',d[-2000:].max(1).values.float().mean().item())
    ok=True
    for m in range(env.M): ok&=bool(((S(x.gather(1,env.perm[m].expand(len(x),-1)))-d).abs()<=1).all())
    print('one move changes a shadow by at most 1:',ok,' parity agrees:',bool(((d-tt[:,None])%2==0).all()) )
    t=time.time(); S(x); print('microseconds per position',(time.time()-t)/len(x)*1e6)
