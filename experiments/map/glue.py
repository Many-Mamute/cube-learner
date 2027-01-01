"""GLUE: make the inner layers of an N-cube behave like one layer, so that it becomes a 3x3, then solve that 3x3.
Map for the first part: only what is RELATIVE matters (which edge pieces sit next to their partners, which centre colours are where),
so all 4.3e19 positions of the hidden 3x3 are one single point of the map. A network learns the way to that point.
1 move = a quarter turn of one layer (any layer)."""
import sys,os,time,math,json,itertools
import numpy as np, torch
from cubes import H48
from uni import Net, ROOT
I3=np.eye(3,dtype=int)
CWROT=[next(h for h in H48[1:24] if (h@I3[a]==I3[a]).all() and (h@I3[(a+1)%3]==-I3[(a+2)%3]).all()) for a in range(3)]   # clockwise seen from the + side
class Glue:
    def __init__(s,N):
        k=s.k=N-1; s.N=N; co=list(range(-k,k+1,2)); fam={}
        for p in itertools.product(co,repeat=3):
            out=[a for a in range(3) if abs(p[a])==k]
            if not out: continue
            inner=tuple(sorted(abs(p[a]) for a in range(3) if a not in out)); kd=len(out)
            for a in (out if kd==3 or (kd==2 and inner==(0,)) else [None]):
                q=np.array(p,float)
                if a is not None: q[a]+=np.sign(q[a])*.5
                fam.setdefault((3-kd,inner),[]).append((tuple(q),p))
        pts=[];cub=[];s.fam=[]
        for (kd,inner),l in sorted(fam.items()):
            left=[q for q,_ in l]; cu=dict(l)
            while left:
                orb=[]
                for h in H48[:24]:
                    q=tuple(h@np.array(left[0]))
                    if q not in orb: orb.append(q)
                left=[q for q in left if q not in orb]
                s.fam.append(('CWZ'[kd] if inner!=(0,) or kd!=1 else 'M',inner,len(pts),len(orb))); pts+=orb; cub+=[cu[q] for q in orb]
        pts=np.array(pts);cub=np.array(cub);S=s.S=len(pts);s.pts,s.cub=pts,cub;idx=s.idx={tuple(q):i for i,q in enumerate(pts)}
        perms=[];s.moves=[]
        for ax in range(3):
            for h in reversed(co):
                for d in (0,1):
                    r=CWROT[ax].T if d else CWROT[ax]; perm=np.arange(S)
                    for i in np.flatnonzero(cub[:,ax]==h): perm[idx[tuple(r@pts[i])]]=i
                    perms.append(perm);s.moves.append((ax,h,d))
        s.perm=torch.tensor(np.array(perms));s.M=len(perms);s.inv=torch.arange(s.M)^1; s.outer=torch.tensor([abs(h)==k for _,h,_ in s.moves])
        s.odd=torch.tensor([int(N%2==0 and abs(h)!=k) for _,h,_ in s.moves],dtype=torch.uint8)      # inner quarter turns change the wing parity
        s.mi={m:i for i,m in enumerate(s.moves)}
        face=np.array([next(2*a+(p[a]<0) for a in range(3) if abs(p[a])==k) for p in cub])
        s.face=face
        # starting points: glued cube, whole cube held in any of the 24 ways. labels: edges = home slot, centres = colour. last entry = parity
        s.R24=np.array([[idx[tuple(h@p)] for p in pts] for h in H48[:24]])             # R24[g][slot]=slot after turning the whole cube
        lab=np.zeros(S,int)
        for kd,_,i,n in s.fam: lab[i:i+n]=face[i:i+n] if kd=='Z' else np.arange(n)
        s.lab0=torch.tensor(lab).to(torch.uint8)
        st=[]
        for g in range(24): x=np.empty(S,int); x[s.R24[g]]=lab; st.append(x)
        s.start=torch.cat([torch.tensor(np.array(st)),torch.zeros(24,1,dtype=torch.long)],1).to(torch.uint8)
        # glued partners. beta: wing slot -> the middle-edge sticker slot (odd N) or the other wing (even N) that belongs next to it
        s.W=[f for f in s.fam if f[0]=='W']; s.Mf=next((f for f in s.fam if f[0]=='M'),None); s.Z=[f for f in s.fam if f[0]=='Z']; s.rel=[]
        base=s.Mf or (s.W[0] if s.W else None)
        for f in s.W:
            if s.Mf is None and f is base:
                b=[idx[tuple(self_m(pts[f[2]+j],k))]-f[2] for j in range(24)]; s.rel.append((f[2],f[2],torch.tensor(b)))
            else:
                q=pts[f[2]]; a=next(a for a in range(3) if abs(q[a])!=k); o=next(x for x in range(3) if x!=a)
                t=q.copy(); t[a]=0 if s.Mf else np.sign(q[a])*base[1][0]
                if s.Mf: t[o]+=np.sign(t[o])*.5
                j0=idx[tuple(t)]; b=np.zeros(24,int)
                for g in range(24): b[s.R24[g][f[2]]-f[2]]=s.R24[g][j0]-base[2]
                s.rel.append((f[2],base[2],torch.tensor(b)))
        s.cs=torch.tensor(np.concatenate([np.arange(0)]+[np.arange(f[2],f[2]+f[3]) for f in s.Z]).astype(int)); s.T=len(s.cs)+24*len(s.rel)+1
        s.off=torch.arange(s.T)*24; s.H=torch.from_numpy(np.random.default_rng(11).integers(-2**62,2**62,(s.T*24,)))
        s.slices=(~s.outer).nonzero()[:,0]
    def enc(s,x):
        o=[x[:,s.cs].long()]; A=torch.arange(24)
        for wi,bi,b in s.rel:
            w=x[:,wi:wi+24].long(); c=x[:,bi:bi+24].long(); pos=torch.empty_like(c).scatter_(1,c,A.expand(len(x),24)); o.append(pos.gather(1,b[w]))
        o.append(x[:,-1:].long()); return torch.cat(o,1)+s.off
    def hash(s,x): return s.H[s.enc(x)].sum(1)
    def step(s,x,m): return torch.cat([x[:,:-1].gather(1,s.perm[m]),x[:,-1:]^s.odd[m][:,None]],1)
    def children(s,x):
        c=x[:,:-1][:,s.perm]; p=x[:,-1:].long()^s.odd[None].long(); return torch.cat([c,p[...,None].to(torch.uint8)],2).reshape(-1,s.S+1)
    def walk(s,n,K):
        x=s.start[torch.randint(0,24,(n,))]; last=None;X=[];A=[]
        for _ in range(K):
            if last is None: m=s.slices[torch.randint(0,len(s.slices),(n,))]
            else: m=torch.randint(0,s.M-1,(n,)); m+=m>=s.inv[last]
            x=s.step(x,m); last=m; X.append(x); A.append(m)
        nx=torch.randint(0,s.M-1,(n,)); nx+=nx>=s.inv[last]
        return torch.cat(X),torch.arange(1,K+1).repeat_interleave(n),torch.cat(A),torch.cat(A[1:]+[nx])
    def atlas(s,limit):
        fr=s.start; hs=[s.hash(fr)]; D=[torch.zeros(24,dtype=torch.uint8)]; d=0; n=24
        while n+len(fr)*s.M*.7<limit or d==0:
            H=[];C=[]
            for i in range(0,len(fr),50000): c=s.children(fr[i:i+50000]); H.append(s.hash(c)); C.append(c)
            c=torch.cat(C); h=torch.cat(H); u,inv=torch.unique(h,return_inverse=True); first=torch.full((len(u),),-1); first[inv]=torch.arange(len(h))
            ok=torch.ones(len(u),dtype=torch.bool)
            for q in hs[-2:]: ok&=~torch.isin(u,q)
            fr=c[first[ok]]; d+=1; hs.append(u[ok]); D.append(torch.full((int(ok.sum()),),d,dtype=torch.uint8)); n+=len(fr)
        h=torch.cat(hs); D=torch.cat(D); o=h.argsort(); s.ah,s.ad,s.ar=h[o],D[o],d; return [len(q) for q in hs]
    def look(s,h):
        i=torch.searchsorted(s.ah,h).clamp(max=len(s.ah)-1); return torch.where(s.ah[i]==h,s.ad[i].long(),99)
    def scramble(s,n,seed=1,L=None):
        g=torch.Generator().manual_seed(seed); x=s.start[:1].repeat(n,1)
        for _ in range(L or 100*s.N): x=s.step(x,torch.randint(0,s.M,(n,),generator=g))
        return x
    def full(s,x0,path):
        """replay on the complete cube"""
        for m in path: x0=x0[s.perm[m]]
        return x0
def self_m(q,k):
    t=q.copy(); a=next(a for a in range(3) if abs(q[a])!=k); t[a]=-t[a]; return t
LAM=float(os.environ.get('LAM',1))
def rate(env,net,s,cum,mode,chunk=16384):
    """score of every next position from one pass per position. P: move probabilities added up along the path. Q: predicted distance.
    PQ: distance minus LAM x log(chance that this is the way back), from one network with both outputs"""
    o=torch.cat([net(env.enc(s[i:i+chunk])) for i in range(0,len(s),chunk)])
    if mode=='P': return (cum[:,None]-o.log_softmax(1)).view(-1)
    if mode=='PQ': return (o[:,:env.M]-LAM*o[:,env.M:].log_softmax(1)).view(-1)
    return o.view(-1)
@torch.inference_mode()
def reduce_beam(env,net,x,W,slack=1,maxd=80,chunk=16384,maxhits=4000,mode='P'):
    """beam over the relative map. returns [(length, path)] of many different ways to reach 'glued' within best+slack moves.
    mode P: move probabilities added up along the path. Q: one pass gives the distance of every next position. V: every next position scored by itself"""
    s=x; cum=torch.zeros(len(s)); par=[]; hp=[env.hash(s)]; best=99; hits=[]; sc=0
    for d in range(maxd):
        a=env.look(hp[-1]); i=(a<99).nonzero()[:,0]
        if len(i): best=min(best,d+int(a[i].min())); hits+=[(d+int(a[j]),d,int(j)) for j in i[a[i].argsort()][:5*maxhits].tolist() if d+int(a[j])<=best+slack]
        if best<99 and d>=best+slack-1: break
        if mode=='V':
            c=env.children(s); h=env.hash(c); u,inv=torch.unique(h,return_inverse=True); first=torch.full((len(u),),len(h)).scatter_reduce(0,inv,torch.arange(len(h)),'amin')
            ok=torch.ones(len(u),dtype=torch.bool)
            for p in hp[-2:]: ok&=~torch.isin(u,p)
            ix=first[ok]; v=torch.cat([net(env.enc(c[ix[i:i+chunk]]))[:,0] for i in range(0,len(ix),chunk)]); sc+=len(ix)
            if len(ix)>W: ix=ix[v.topk(W,largest=False).indices]
            par.append(ix); s=c[ix]; hp.append(h[ix]); continue
        q=rate(env,net,s,cum,mode,chunk); sc+=len(s); n=min(len(q),3*W); ix=q.topk(n,largest=False).indices
        c=env.step(s[ix//env.M],ix%env.M); h=env.hash(c); u,inv=torch.unique(h,return_inverse=True); first=torch.full((len(u),),n).scatter_reduce(0,inv,torch.arange(n),'amin')
        ok=torch.zeros(n,dtype=torch.bool); ok[first]=True
        for p in hp[-2:]: ok&=~torch.isin(h,p)
        k=ok.nonzero()[:,0][:W]; par.append(ix[k]); s=c[k]; cum=q[ix[k]]; hp.append(h[k])
    hits=sorted(t for t in hits if t[0]<=best+slack)[:maxhits]; out=[]
    for L,d,j in hits:
        path=[]; i=j
        for p in reversed(par[:d]): path.append(int(p[i])%env.M); i=int(p[i])//env.M
        out.append((L,path[::-1]))
    return best,out,sc
def finish_all(env,x,path,L):
    """every shortest way to complete `path` to a glued cube"""
    y=x
    for m in path: y=env.step(y,torch.tensor([m]))
    todo=[(y,path)]
    while len(todo[0][1])<L:
        r=L-len(todo[0][1])-1; nx=[]
        for y,p in todo:
            c=env.children(y); 
            for i in (env.look(env.hash(c))==r).nonzero()[:,0].tolist(): nx.append((c[i:i+1],p+[i]))
        todo=nx
    return [p for _,p in todo]
if __name__=='__main__':
    for N in (4,5,6):
        e=Glue(N); print(N,[(f[0],f[1]) for f in e.fam],'moves',e.M,'tokens',e.T)
        h=e.hash(e.start)
        y=e.start
        for m in torch.randint(0,e.M,(60,)).tolist(): 
            if e.outer[m]: y=e.step(y,torch.full((24,),m))
        assert (e.hash(y)==h).all(),'outer turns must not move the map point'
        print('   atlas by distance',e.atlas(300000))
