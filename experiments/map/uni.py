"""One engine, one network recipe, one search for every cube size and for every partial goal ("these families solved").
Positions are held with the back-down-left corner still, so a turned whole cube is the same cube. 1 move = a quarter turn of one layer."""
import sys,os,time,math,json,itertools
import numpy as np, torch
from cubes import H48
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
class Env:
    def __init__(s,N,goal=None,outer=False):
        """goal: list of family names to solve (None = all). outer: only outer layers turn (3x3, to compare with the optimal solver)"""
        k=N-1; s.N=N; co=list(range(-k,k+1,2)); fam={}
        for p in itertools.product(co,repeat=3):
            out=[a for a in range(3) if abs(p[a])==k]
            if not out: continue
            inner=tuple(sorted(abs(p[a]) for a in range(3) if a not in out)); kd=len(out)
            sts=out if kd==3 or (kd==2 and inner==(0,)) else [None]
            for a in sts:
                q=np.array(p,float)
                if a is not None: q[a]+=np.sign(q[a])*.5
                fam.setdefault((3-kd,inner),[]).append((tuple(q),p))
        dep={h:(k-h)//2 for h in co if h>=0}                     # layer depth: 0 outer, 1, 2, ..
        s.fam=[]; pts=[]; cub=[]; lab=[]
        for (kd,inner),l in sorted(fam.items()):
            left=[q for q,_ in l]; cu=dict(l)
            while left:
                orb=[]
                for h in H48[:24]:
                    q=tuple(h@np.array(left[0]))
                    if q not in orb: orb.append(q)
                left=[q for q in left if q not in orb]; i0=len(pts)
                mid=(inner==(0,)) if kd==1 else None
                if kd==0: nm='C'
                elif kd==1: nm='M' if mid else f'W{dep[inner[0]]}'
                else:
                    a,b=inner
                    if a==b==0: nm='F'
                    elif a==b: nm=f'X{dep[a]}'
                    elif a==0: nm=f'T{dep[b]}'
                    else: nm=f'O{dep[b]}{dep[a]}'+('b' if any(f[0]==f'O{dep[b]}{dep[a]}' for f in s.fam) else '')
                pts+=orb; cub+=[cu[q] for q in orb]; n=len(orb)
                if kd==2: lab+=[2*a+(q[a]<0) for q in orb for a in range(3) if abs(q[a])==k]
                else: lab+=list(range(n))
                s.fam.append((nm,i0,n))
        pts=np.array(pts); cub=np.array(cub); idx={tuple(q):i for i,q in enumerate(pts)}; S=len(pts); s.pts=pts
        perms=[]; s.moves=[]
        for ax in range(3):
            n=np.eye(3,dtype=int)[ax]; u=np.eye(3,dtype=int)[(ax+1)%3]
            q=next(h for h in H48[1:24] if (h@n==n).all() and (h@u==-np.eye(3,dtype=int)[(ax+2)%3]).all())     # clockwise seen from the + side
            for h in reversed(co):
                if outer and abs(h)!=k: continue
                for d,r in enumerate((q,q.T)):
                    sel=cub[:,ax]==h
                    if h==-k: sel=~sel; r=r.T
                    perm=np.arange(S)
                    for i in np.flatnonzero(sel): perm[idx[tuple(r@pts[i])]]=i
                    perms.append(perm); s.moves.append((ax,(k-h)//2,d))
        s.perm_full=np.array(perms); lab=np.array(lab)
        keep=[f for f in s.fam if goal is None or f[0] in goal]; ks=np.concatenate([np.arange(i,i+n) for _,i,n in keep])
        new=-np.ones(S,int); new[ks]=np.arange(len(ks)); s.goal=[f[0] for f in keep]
        # reference slots: enough to know the whole position (1 sticker per corner / middle edge; the still corner is skipped)
        ref=[]; s.reffam=[]; seen=set(); s.fo=[]; off=0; o2=0
        for nm,i,n in keep:
            for j in range(i,i+n):
                c=tuple(cub[j])
                if c in seen or c==(-k,-k,-k): continue
                if nm in 'CM': seen.add(c)
                ref.append(new[j]); s.reffam.append(nm)
        s.S=len(ks); s.perm=torch.tensor(new[s.perm_full[:,ks]]); assert (s.perm>=0).all()
        s.ref=torch.tensor(ref); s.R=len(ref); s.M=len(perms); s.sol=torch.tensor(lab[ks]).to(torch.uint8); s.off=torch.arange(s.R)*24
        # moves that leave every goal piece alone are useless; drop exact duplicates too
        u=[]; sn=set([s.perm.new_tensor(range(s.S)).numpy().tobytes()])
        for m in range(s.M):
            b=s.perm[m].numpy().tobytes()
            if b not in sn: sn.add(b); u.append(m)
        s.use=u; s.perm=s.perm[u]; s.M=len(u); s.moves=[s.moves[m] for m in u]
        pb={s.perm[m].numpy().tobytes():m for m in range(s.M)}
        s.inv=torch.tensor([pb[torch.argsort(s.perm[m]).numpy().tobytes()] for m in range(s.M)])
        s.pref=s.perm[:,s.ref]
        g=np.random.default_rng(5); s.H=torch.from_numpy(g.integers(-2**62,2**62,(s.R,24))).view(-1)
    def enc(s,x): return x[:,s.ref].long()+s.off
    def hash(s,x): return s.H[s.enc(x)].sum(1)
    def walk(s,n,K):
        """states (K*n,S), t, last move, next move"""
        x=s.sol.repeat(n,1); last=None; X=[];A=[]
        for _ in range(K+1):
            if last is None: m=torch.randint(0,s.M,(n,))
            else: m=torch.randint(0,s.M-1,(n,)); m+=m>=s.inv[last]
            x=x.gather(1,s.perm[m]); last=m; X.append(x); A.append(m)
        return torch.cat(X[:K]),torch.arange(1,K+1).repeat_interleave(n),torch.cat(A[:K]),torch.cat(A[1:])
    def atlas(s,limit):
        """every position within r moves of solved, as sorted hashes + exact distance (r as large as `limit` positions allow)"""
        fr=s.sol[None]; hs=[s.hash(fr)]; D=[torch.zeros(1,dtype=torch.uint8)]; d=0; n=1; pv=torch.empty(0,dtype=torch.long)
        while True:
            if n+len(fr)*s.M*.8>limit and d>0: break
            H=[];C=[]
            for i in range(0,len(fr),200000):
                c=fr[i:i+200000][:,s.perm].reshape(-1,s.S); H.append(s.hash(c)); C.append(c)
            c=torch.cat(C); h=torch.cat(H); u,inv=torch.unique(h,return_inverse=True); first=torch.full((len(u),),-1); first[inv]=torch.arange(len(h))
            ok=~torch.isin(u,hs[-1]); 
            if d: ok&=~torch.isin(u,hs[-2])
            fr=c[first[ok]]; d+=1; hs.append(u[ok]); D.append(torch.full((int(ok.sum()),),d,dtype=torch.uint8)); n+=len(fr)
            if not len(fr): break
        h=torch.cat(hs); D=torch.cat(D); o=h.argsort(); s.ah,s.ad=h[o],D[o]; s.ar=d; return n
    def look(s,h):
        i=torch.searchsorted(s.ah,h).clamp(max=len(s.ah)-1); return torch.where(s.ah[i]==h,s.ad[i].long(),99)
    def finish(s,x):
        """exact shortest moves from a position inside the atlas"""
        p=[]; x=x[None]
        while True:
            d=int(s.look(s.hash(x))[0])
            if d==0: return p
            c=x[:,s.perm][0]; i=int((s.look(s.hash(c))==d-1).nonzero()[0]); p.append(i); x=c[i:i+1]
BF=True
class Net(torch.nn.Module):
    def __init__(s,R,M,W,blocks=2,norm=False):
        super().__init__(); s.W=W; s.e=torch.nn.Parameter(torch.randn(R*24,W)*R**-.5); s.b=torch.nn.Parameter(torch.zeros(W))
        s.l=torch.nn.ModuleList(torch.nn.Linear(W,W) for _ in range(2*blocks)); s.n=torch.nn.ModuleList(torch.nn.LayerNorm(W) for _ in range(blocks)) if norm else None
        s.o=torch.nn.Linear(W,M); torch.nn.init.zeros_(s.o.weight); torch.nn.init.zeros_(s.o.bias)
    def forward(s,x):
        h=torch.relu(torch.nn.functional.embedding_bag(x,s.e,mode='sum')+s.b)
        with torch.autocast('cpu',torch.bfloat16,enabled=BF):
            for i in range(0,len(s.l),2):
                z=s.n[i//2](h) if s.n else h
                h=h+torch.relu(s.l[i+1](torch.relu(s.l[i](z)))) if s.n else torch.relu(h+s.l[i+1](torch.relu(s.l[i](h))))
            y=s.o(h)
        return y.float()
@torch.inference_mode()
def beam(env,net,mode,start,W,maxd,keep=1,chunk=32768,eval_cap=None):
    """mode V: score every child. Q: one pass per parent scores all its children. P: same with move probabilities (added up along the path).
    Stops with the best total = moves so far + exact atlas distance. Returns list of (length, moves)"""
    s=start; par=[]; sc=0; hp=[env.hash(s)]; best=None; cum=torch.zeros(len(s)); 
    for d in range(maxd):
        a=env.look(hp[-1]); i=int(a.argmin())
        if a[i]<99 and (best is None or d+int(a[i])<best[0]):
            path=[];j=i
            for p in reversed(par): path.append(int(p[j])%env.M); j=int(p[j])//env.M
            best=(d+int(a[i]),path[::-1]+env.finish(s[i]))
        if best and best[0]<=d+env.ar: break                   # nothing shorter can still turn up (atlas reaches ar moves)
        B=len(s)
        if mode=='V':
            c=s[:,env.perm].reshape(-1,env.S); h=env.hash(c); so,o=h.sort(); nw=torch.ones(len(h),dtype=torch.bool); nw[1:]=so[1:]!=so[:-1]
            for q in hp[-2:]: nw&=~torch.isin(so,q)
            ix=o[nw]; v=torch.cat([net(env.enc(c[ix[i:i+chunk]]))[:,0] for i in range(0,len(ix),chunk)]); sc+=len(ix)
            if len(ix)>W: ix=ix[v.topk(W,largest=False).indices]
            par.append(ix); s=c[ix]; hp.append(h[ix])
        else:
            q=torch.cat([net(env.enc(s[i:i+chunk])) for i in range(0,B,chunk)]); sc+=B
            if mode=='P': q=cum[:,None]-q.log_softmax(1)
            q=q.view(-1); n=min(len(q),3*W); ix=q.topk(n,largest=False).indices      # best first
            c=s[ix//env.M].gather(1,env.perm[ix%env.M]); h=env.hash(c)
            u,inv=torch.unique(h,return_inverse=True); first=torch.full((len(u),),n).scatter_reduce(0,inv,torch.arange(n),'amin')
            ok=torch.zeros(n,dtype=torch.bool); ok[first]=True
            for p in hp[-2:]: ok&=~torch.isin(h,p)
            k=ok.nonzero()[:,0][:W]; par.append(ix[k]); s=c[k]; cum=q[ix[k]]; hp.append(h[k])
    return best,sc
def train(env,net,mode,mins,K,n=1000,bs=2600,lr0=1e-3,log=60,ema=.999,lr_end=2e-5,seed=0,opt=None):
    import copy
    avg=copy.deepcopy(net); opt=opt or torch.optim.Adam(net.parameters(),lr=lr0); t0=time.time(); i=0; L=[]; tl=t0
    while (el:=time.time()-t0)<mins*60:
        for g in opt.param_groups: g['lr']=lr_end+(lr0-lr_end)*(.5+.5*math.cos(math.pi*min(1,el/mins/60)))
        x,t,la,nx=env.walk(n,K); x=env.enc(x); tf=t.float(); bk=env.inv[la]
        for j in torch.randperm(len(x)).split(bs):
            y=net(x[j])
            if mode=='V': l=((y[:,0]+K/2-tf[j])**2).mean()
            elif mode=='P': l=torch.nn.functional.cross_entropy(y,bk[j])
            else: l=(((y.gather(1,bk[j][:,None])[:,0]+K/2-tf[j]+1)**2).mean()+((y.gather(1,nx[j][:,None])[:,0]+K/2-tf[j]-1)**2).mean())/2
            opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(),50.); opt.step(); i+=1; L.append(l.item())
            with torch.no_grad(): torch._foreach_lerp_(list(avg.parameters()),list(net.parameters()),1-min(ema,i/(i+10)))
        if time.time()-tl>log: tl=time.time(); print(f'  {el:.0f}s step {i} loss {np.mean(L[-500:]):.4f}',flush=True)
    return avg,i,float(np.mean(L[-1000:])),opt
def parse(env,sc):
    """Ordinary move names (held by the centres) -> moves of this engine (held by the back-down-left corner): follow how the two views drift apart."""
    out=[]; M={m:i for i,m in enumerate(env.moves)}; N=env.N; k=N-1; I=np.eye(3,dtype=int); V=I.copy()
    Q=[next(h for h in H48[1:24] if (h@I[a]==I[a]).all() and (h@I[(a+1)%3]==-I[(a+2)%3]).all()) for a in range(3)]
    for t in sc.split():
        w=t.endswith("'"); t=t.rstrip("'"); ly=int(t[:-1] or 1)-1; f=t[-1]; a='RUF'.find(f); far=a<0
        if far: a='LDB'.find(f); ly=N-1-ly
        d=int(w)^int(far); n=V@I[a]; a2=int(np.abs(n).argmax()); 
        if n[a2]<0: ly=N-1-ly; d^=1
        out.append(M[(a2,ly,d)])
        if ly==N-1: r=Q[a2].T if d else Q[a2]; V=r.T@V
    return out
def scrambles(env,n,name=None,length=None,seed=7):
    """n test cubes: from the repo's benchmark file when there is one, else long random scrambles"""
    f=ROOT+f'/benchmarks/{name}.json' if name else None; X=[];opt=[]
    if f:
        B=json.load(open(f))[:n]
        for b in B:
            x=env.sol.clone()
            for m in parse(env,b['scramble'] if isinstance(b,dict) else b): x=x[env.perm[m]]
            X.append(x[None]); opt.append(b.get('at_least') if isinstance(b,dict) else None)
    else:
        g=torch.Generator().manual_seed(seed)
        for _ in range(n):
            x=env.sol.clone()
            for m in torch.randint(0,env.M,(length or 60*env.N,),generator=g).tolist(): x=x[env.perm[m]]
            X.append(x[None]); opt.append(None)
    return X,opt
def evaluate(env,net,mode,cubes,opt,W,maxd,verbose=False):
    L=[];G=[];t=time.time();ev=0
    for x,o in zip(cubes,opt):
        b,sc=beam(env,net,mode,x,W,maxd); ev+=sc
        if b:
            y=x
            for m in b[1]: y=y[:,env.perm[m]]
            assert (y==env.sol).all()                           # a solution only counts if replaying it solves the cube
            L.append(b[0]); 
            if o: G.append(b[0]-o)
        if verbose: print('   ',b[0] if b else None,round(time.time()-t),flush=True)
    return f"{mode} W={W}: solved {len(L)}/{len(cubes)} avg {np.mean(L) if L else float('nan'):.2f}"+(f" gap<={np.mean(G):.2f}" if G else '')+f" evals/cube {ev/len(cubes):.0f} sec/cube {(time.time()-t)/len(cubes):.1f}"
