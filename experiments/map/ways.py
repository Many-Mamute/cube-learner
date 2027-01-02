"""Fold in as many ways as possible. The search keeps one copy of each map point, but remembers EVERY route into it, so a few thousand
points hold up to billions of different folds. Each fold leaves a different 3x3; the 3x3 network picks the promising ones."""
from solve import *
import collections
@torch.inference_mode()
def dag(env,net,x,W,slack=2,maxd=70,chunk=16384,mode='P',cand=4):
    s=x[None]; cum=torch.zeros(1); hp=[env.hash(s)]; lay=[]; S=[s]; ent=[]; sc=0; first_d=None; cnt=[torch.ones(1,dtype=torch.float64)]
    for d in range(maxd):
        a=env.look(hp[-1]); i=(a==env.ar).nonzero()[:,0] if d else (a<99).nonzero()[:,0]
        if len(i): ent.append((d,i)); first_d=d if first_d is None else first_d
        if first_d is not None and d>=first_d+slack: break
        if mode=='V':
            c=env.children(s); h=env.hash(c); ix=torch.arange(len(h)); q=None
        else:
            q=rate(env,net,s,cum,mode,chunk); sc+=len(s); n=min(len(q),cand*W); ix=q.topk(n,largest=False).indices
            c=env.step(s[ix//env.M],ix%env.M); h=env.hash(c)
        n=len(ix); u,inv=torch.unique(h,return_inverse=True); first=torch.full((len(u),),n).scatter_reduce(0,inv,torch.arange(n),'amin'); ok=torch.ones(len(u),dtype=torch.bool)
        for p in hp[-2:]: ok&=~torch.isin(u,p)
        g=ok.nonzero()[:,0]; r=first[g]
        if mode=='V': v=torch.cat([net(env.enc(c[r[i:i+chunk]]))[:,0] for i in range(0,len(r),chunk)]); sc+=len(r); o=v.topk(min(W,len(r)),largest=False).indices
        elif mode=='P': ps=-torch.zeros(len(u)).scatter_reduce(0,inv,-q[ix],'amax',include_self=False)[g]; o=ps.topk(min(W,len(r)),largest=False).indices
        else: o=q[ix[r]].topk(min(W,len(r)),largest=False).indices
        g=g[o]; r=r[o]; new=torch.full((len(u),),-1); new[g]=torch.arange(len(g)); t=new[inv]; e=(t>=0).nonzero()[:,0]
        lay.append((t[e],ix[e]//env.M,ix[e]%env.M)); cnt.append(torch.zeros(len(g),dtype=torch.float64).index_add_(0,t[e],cnt[-1][ix[e]//env.M]))
        s=c[r]; cum=q[ix[r]] if q is not None else None; hp.append(h[r]); S.append(s)
    return lay,cnt,S,ent,sc
def pick(node,lay,cnt_prev,n_nodes):
    """for each sample sitting on `node`, choose one incoming route with chance proportional to the number of routes behind it"""
    to,fr,mv=lay; w=cnt_prev[fr]; o=torch.argsort(to,stable=True); to,fr,mv,w=to[o],fr[o],mv[o],w[o]; cs=torch.cat([torch.zeros(1,dtype=torch.float64),w.cumsum(0)])
    st=torch.searchsorted(to,torch.arange(n_nodes)); en=torch.searchsorted(to,torch.arange(n_nodes),right=True)
    z=cs[st[node]]+torch.rand(len(node),dtype=torch.float64)*(cs[en[node]]-cs[st[node]]); i=(torch.searchsorted(cs,z,right=True)-1); i=torch.minimum(torch.maximum(i,st[node]),en[node]-1)
    return fr[i],mv[i]
@torch.inference_mode()
def sample(env,lay,cnt,S,d,nodes,B):
    """B random folds that enter the exact zone at search depth d. returns moves (B, length)"""
    # exact tail: from the zone's edge to glued, all shortest ways
    s=S[d][nodes]; r0=int(env.look(env.hash(s))[0]); tl=[]; tc=[cnt[d][nodes]]
    for r in range(r0-1,-1,-1):
        c=env.children(s); h=env.hash(c); i=(env.look(h)==r).nonzero()[:,0]; u,inv=torch.unique(h[i],return_inverse=True); f=torch.full((len(u),),len(i)).scatter_reduce(0,inv,torch.arange(len(i)),'amin')
        tl.append((inv,i//env.M,i%env.M)); tc.append(torch.zeros(len(u),dtype=torch.float64).index_add_(0,inv,tc[-1][i//env.M])); s=c[i[f]]
    tot=float(tc[-1].sum()); z=torch.multinomial(tc[-1]/tc[-1].max(),B,replacement=True); mv=[]
    for k in range(len(tl)-1,-1,-1): z,m=pick(z,tl[k],tc[k],len(tc[k+1])); mv.append(m)
    z=nodes[z]
    for k in range(d-1,-1,-1): z,m=pick(z,lay[k],cnt[k],len(cnt[k+1])); mv.append(m)
    return torch.stack(mv[::-1],1),tot
class Frames:
    """the same cube seen through every symmetry of the puzzle (48 turns/mirrors, x2 inside-out): a network that isn't symmetric finds different folds in each"""
    def __init__(s,env):
        from symnet import group
        s.L=[]; fam=env.fam
        for sp,fm,mm in group(env):
            lab=np.zeros((env.S,24),int)
            for f in fam:
                for i in range(f[2],f[2]+f[3]): lab[i]=(list(fm)+[0]*18) if f[0]=='Z' else sp[f[2]:f[2]+24]-f[2]
            s.L.append((torch.tensor(sp),torch.tensor(lab).to(torch.uint8),torch.argsort(torch.tensor(mm))))
    def go(s,x,k):
        sp,lab,_=s.L[k]; y=x.clone(); y[sp]=lab[torch.arange(len(sp)),x[:-1].long()]; return y
    def back(s,m,k): return s.L[k][2][m]
@torch.inference_mode()
def solve(S_,x,W1,W3,slack=2,B=100000,top=None,mode='P',net=None,frames=(0,),margin=3):
    """frames: which symmetric views to fold from. Folds longer than the best one + margin are dropped."""
    e=S_.e; t=time.time(); F_=S_.frames; got=[]
    for k in frames:
        k,r=k if isinstance(k,tuple) else (k,None); z=F_.go(x,k) if k else x
        if r is not None: z=e.step(z[None],torch.tensor([r]))[0]          # this search starts after a fixed first move, so it ends in other folds
        lay,cnt,St,ent,sc=dag(e,net or S_.net,z,W1,slack,mode=mode)
        for d,nodes in ent:
            m,tot=sample(e,lay,cnt,St,d,nodes,B)
            if r is not None: m=torch.cat([torch.full((len(m),1),r,dtype=m.dtype),m],1)
            got.append((F_.back(m,k) if k else m,tot))
        del lay,cnt,St
    if not got: return None
    best=min(m.shape[1] for m,_ in got); X=[];P=[];O=[];Y_=[]; n=collections.Counter()
    for m,tot in got:
        if m.shape[1]>best+margin: continue
        y=x[None].expand(len(m),-1)
        for k in range(m.shape[1]): y=e.step(y,m[:,k])
        v=torch.randint(0,2**62,(e.S,),generator=torch.Generator().manual_seed(1)); key=(y[:,:-1].long()*v).sum(1); _,inv=torch.unique(key,return_inverse=True); f=torch.full((int(inv.max())+1,),len(y)).scatter_reduce(0,inv,torch.arange(len(y)),'amin')
        y,m=y[f],m[f]; Y,g,ok=S_.to3(y); i=ok.nonzero()[:,0]; n[m.shape[1]]+=len(i)
        if len(i): X.append(Y[i]); O.append(torch.full((len(i),),m.shape[1])); P.append((m,g,i))
    if not X: return None
    t1=time.time()-t; X=torch.cat(X); O=torch.cat(O); src=torch.cat([torch.full((len(i),),k) for k,(_,_,i) in enumerate(P)]); loc=torch.cat([i for _,_,i in P])
    v=S_.t.val(X)+O; k=v.topk(min(len(v),top or 4*W3),largest=False).indices
    b,sc3=S_.t.beam(X[k],O[k],W3)
    if b[1] is None: return None
    j=int(k[b[1]]); m,g,_=P[int(src[j])]; l=int(loc[j]); mv=m[l].tolist()+S_.back(int(g[l]),b[2])
    return dict(total=b[0],fold=m.shape[1],shortest=best,folds=dict(sorted(n.items())),guess=round(float(v.min()),1),moves=mv,sec=(round(t1,1),round(time.time()-t-t1,1)))
def load(N,f,mode):
    e=Glue(N); w=torch.load(f); w=w.get('avg',w)
    if w['e'].shape[1 if w['b'].dim()==2 else 0]//24>e.T:      # a network that also reads the exact part distances
        from scan4 import GlueScan
        e=GlueScan(N)
    if 'e' in w and w['e'].shape[0]<w['e'].shape[1] and w['b'].dim()==2:      # symmetric network
        from symnet import SymNet
        net=SymNet(e,w['e'].shape[0],sum(k.startswith('k.') for k in w)//2,'glue',heads=w['o'].shape[1]//e.M); net.load_state_dict(w); net.env=[e]; return net.freeze()
    net=Net(e.T,w['o.weight'].shape[0],w['b'].shape[0],sum(k.endswith('weight') and k.startswith('l.') for k in w)//2); net.load_state_dict(w); net.env=[e]; return net
if __name__=='__main__':
    N,f,mode=int(sys.argv[1]),sys.argv[2],sys.argv[3]; W1,W3,n,sl,B=map(int,sys.argv[4:9]); torch.set_num_threads(int(os.environ.get('TH',4))); torch.manual_seed(0)
    net=load(N,f,mode); N3=os.environ.get('NET3','nets/optimal3.npz')
    if N3.endswith('.pt'):      # a network from three.py
        from threeq import ThreeQ
    S=Solver(N,net,ThreeQ(N3) if N3.endswith('.pt') else Three(N3),net.env[0]); S.frames=Frames(S.e); NF=int(os.environ.get('FRAMES',1)); fr=list(range(len(S.frames.L)))[::max(1,len(S.frames.L)//NF)][:NF]+[(0,m) for m in range(int(os.environ.get('ROOTS',0)))]; MG=int(os.environ.get('MARGIN',3)); S.e.atlas(int(os.environ.get('ATLAS',1000000))); print('exact zones: fold',S.e.ar,'3x3',S.t.ar,flush=True); tot=[]
    L=int(os.environ.get('LEN',0)) or None
    PUB=os.environ.get('PUB'); X=None; sols={}
    if PUB:      # the cubes of the public competition, from this number on, next to the best public solution
        z=np.load('corpus4.npz'); X=[]; pb=[]
        for c in range(int(PUB),int(PUB)+n):
            k=np.flatnonzero(z['cube']==c); k=k[z['length'][k].argmin()]; x=S.e.start[:1]; pb.append(int(z['length'][k]))
            for m in reversed(z['moves'][k][:pb[-1]].tolist()): x=S.e.step(x,S.e.inv[torch.tensor([int(m)])])
            X.append(x[0])
        print('best public lengths',pb,'average',np.mean(pb),flush=True)
    for i,x in enumerate(X if PUB else S.e.scramble(n,seed=int(os.environ.get('SCR',5)),L=L)):
        r=solve(S,x,W1,W3,sl,B,mode=mode,frames=fr,margin=MG)
        if r: assert S.check(x,r['moves']) and len(r['moves'])==r['total']; tot.append(r['total']); sols[(int(PUB) if PUB else 0)+i]=r['moves']; os.makedirs('out',exist_ok=True); json.dump(sols,open(f'out/ways_{PUB or 0}.json','w')); print(i,{k:v for k,v in r.items() if k!='moves'},flush=True)
        else: print(i,'not solved',flush=True)
    print(f'N={N} {mode} W1={W1} W3={W3} slack={sl} B={B} views={NF} roots={len(fr)-NF} margin={MG}: solved {len(tot)}/{n} average {np.mean(tot) if tot else None} quarter turns of single layers')
