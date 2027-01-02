"""The 3x3 end of the 4x4 solver with a network from three.py: one look at a cube scores all 12 next cubes, where the older one looks at each next cube by itself."""
from solve import *
import three as t3
class ThreeQ:
    def __init__(s,f,limit=11000000):
        z=torch.load(f); fl,W,s.K=z['flags'],z['W'],z['K']; s.e=e=t3.Cube(); s.tk=t3.Tokens(fl,t3.Scan() if 'c' in fl else None); s.net=t3.Nt(s.tk,W,'s' in fl); s.net.load_state_dict(z['avg']); s.net.freeze(); e.atlas(limit); s.ar=e.ar
        # piece rotations (walk3) -> 48 stickers
        P=t3.pts; ix={tuple(np.round(p,2)):i for i,p in enumerate(P)}; c=t3.cub; home=w3._c.home[w3.PIECES]; s.S=[]; n=len(home); slot=np.full((n,24,3),48); occ=np.zeros((n,3),int)
        for p,h in enumerate(home):
            st=[j for j in range(48) if (np.sign(c[j])==np.sign(h)).all()]; st+=st[:1]*(3-len(st))
            for k,j in enumerate(st):
                occ[p,k]=j%24
                for r in range(24): slot[p,r,k]=ix[tuple(np.round(ROT[r]@P[j],2))]
        s.slot,s.occ=torch.tensor(slot),torch.tensor(occ).to(torch.uint8)
        x=w3._c and torch.zeros(1,n,dtype=torch.long); g=torch.Generator().manual_seed(1)
        assert (s.conv(x)==e.sol).all()
        for _ in range(30): x=w3.expand(x)[torch.randint(0,12,(1,),generator=g)]
        a=s.conv(w3.expand(x)); b=s.conv(x)[:,e.perm][0]; s.mv=torch.tensor([int((a==q).all(1).nonzero()[0]) for q in b])          # our move -> walk3 move
        assert sorted(s.mv.tolist())==list(range(12))
    def conv(s,x):
        n,P=x.shape; o=torch.zeros(n,49,dtype=torch.uint8); sl=s.slot[torch.arange(P),x.long()].reshape(n,-1); o.scatter_(1,sl,s.occ.reshape(-1).expand(n,-1)); return o[:,:48]
    @torch.inference_mode()
    def q(s,x,chunk=16384): return torch.cat([s.net(s.tk(x[i:i+chunk])) for i in range(0,len(x),chunk)])+s.K/2
    def val(s,x): return s.q(s.conv(x)).min(1).values+1
    @torch.inference_mode()
    def beam(s,starts,off,W,maxd=32,best0=999):
        """starts: 3x3 cubes, off: moves already spent on each. Returns (total, start index, 3x3 moves), number of looks"""
        e=s.e; X=s.conv(starts); V=s.q(X).min(1).values+1; lo=int(off.min()); best=(best0,None,None); par=[]; fr=None; hp=[]; sc=len(X)
        for t in range(maxd):
            i=(off==lo+t).nonzero()[:,0]; c=X[i]; v=V[i]; src=-1-i
            if fr is not None:
                q=s.q(fr).view(-1); sc+=len(fr); ix=q.topk(min(len(q),3*W),largest=False).indices; ch=fr[ix//12].gather(1,e.perm[ix%12]); h=e.hash(ch); u,inv=torch.unique(h,return_inverse=True); first=torch.full((len(u),),len(ix)).scatter_reduce(0,inv,torch.arange(len(ix)),'amin'); ok=torch.zeros(len(ix),dtype=torch.bool); ok[first]=True
                for p in hp[-2:]: ok&=~torch.isin(h,p)
                k=ok.nonzero()[:,0][:W]; c=torch.cat([ch[k],c]); v=torch.cat([q[ix[k]],v]); src=torch.cat([ix[k],src])
            if len(c)>W: k=v.topk(W,largest=False).indices; c,src=c[k],src[k]
            par.append(src); fr=c; h=e.hash(fr); hp.append(h); a=e.look(h); j=int(a.argmin())
            if a[j]<99 and lo+t+int(a[j])<best[0]:
                p=[];tt=t;q=int(src[j]); i=j
                while q>=0: p.append(q%12); tt-=1; i=q//12; q=int(par[tt][i])
                best=(lo+t+int(a[j]),-1-q,[int(s.mv[m]) for m in p[::-1]+e.finish(fr[j])])
            if best[0]<=lo+t+s.ar: break
        return best,sc
