"""How far is a network from the lowest error that ANY network could reach? On the 2x2 this can be answered exactly.
All 3,674,160 positions are listed, and the chance of every scramble length for every position is worked out without sampling.
So the lowest possible training error ("floor") is a known number, and so is a network's exact error over every position.
python floor2.py floor K            only the floor, and how well a network AT the floor would solve
python floor2.py tied|free W steps K seed"""
from uni import *
NM=6
def table(env,fn='/tmp/t2.pt'):
    if os.path.exists(fn): return torch.load(fn)
    X=[env.sol[None]]; H=[env.hash(X[0])]; D=[torch.zeros(1,dtype=torch.long)]; d=0
    while len(X[-1]):
        c=torch.cat([x[:,env.perm].reshape(-1,env.S) for x in X[-1].split(200000)]); h=torch.cat([env.hash(y) for y in c.split(500000)]); u,inv=torch.unique(h,return_inverse=True); f=torch.full((len(u),),-1); f[inv]=torch.arange(len(h))
        ok=~torch.isin(u,torch.cat(H[-2:])); X.append(c[f[ok]]); H.append(u[ok]); d+=1; D.append(torch.full((int(ok.sum()),),d))
    X,H,D=torch.cat(X),torch.cat(H),torch.cat(D); so,o=H.sort(); N=torch.stack([o[torch.searchsorted(so,torch.cat([env.hash(y[:,env.perm[m]]) for y in X.split(500000)]))] for m in range(env.M)],1)
    torch.save((X,D,N),fn); return X,D,N
def exact(env,N,K):
    """p[k][s]: chance that a k-move scramble (never undoing the last move) ends in position s. Returns weight, best possible prediction, floor"""
    n=len(N); q=torch.zeros(n,NM,dtype=torch.float64); q[N[0],torch.arange(NM)]=1/NM; m0=torch.zeros(n,dtype=torch.float64); m1=m0.clone(); m2=m0.clone()
    for k in range(1,K+1):
        p=q.sum(1); m0+=p; m1+=k*p; m2+=k*k*p
        if k<K:
            r=torch.zeros_like(q)
            for m in range(NM): r[:,m].index_add_(0,N[:,m],(p-q[:,env.inv[m]])/(NM-1))
            q=r
    seen=m0>0; best=torch.where(seen,m1/m0.clamp(min=1e-300),torch.tensor(float('nan'),dtype=torch.float64)); return m0/K,best,float((m2-torch.nan_to_num(best)**2*m0).sum()/K),seen
def quality(v,D,N):
    """follow the best-looking neighbour with no search at all, from every one of the 3.67 million positions"""
    v=v.clone(); v[0]=-1e9                                   # the solver can see when it is done
    nx=N.gather(1,v[N.view(-1)].view(-1,NM).argmin(1,keepdim=True))[:,0]; good=(D[nx]==D-1)[1:].double().mean().item()
    x=torch.arange(len(D)); st=torch.where(x==0,0,-1)
    for t in range(1,41): x=torch.where(st>=0,x,nx[x]); st=torch.where((st<0)&(x==0),t,st)
    return dict(right_next_move=round(good,5),solved=round((st>=0).double().mean().item(),5),optimal=round((st==D).double().mean().item(),5))
if __name__=='__main__':
    torch.set_num_threads(int(os.environ.get('TH',4))); env=Env(2); assert env.M==NM; X,D,N=table(env); assert len(D)==3674160
    if sys.argv[1]=='floor':
        for K in map(int,sys.argv[2].split(',')):
            w,best,L,seen=exact(env,N,K); print('K',K,'floor of the squared error',round(L,5),'positions reached',int(seen.sum()),'network at the floor:',quality(torch.nan_to_num(best,nan=99.),D,N),flush=True)
        print('true distance instead:',quality(D.double(),D,N)); sys.exit()
    kind,W,steps,K,seed=sys.argv[1],*map(int,sys.argv[2:6]); torch.manual_seed(seed); w,best,L,seen=exact(env,N,K)
    if kind=='tied':
        from symnet import Direct,SymNet
        e=Direct(2); net=SymNet(e,W//48,2,'direct','V'); sm=torch.tensor([e.idx[tuple(p)] for p in env.pts]); T=torch.zeros_like(X); T[:,sm]=sm[X.long()].to(X.dtype); off=torch.arange(24)*24
        enc=lambda i: T[i].long()+off; run=lambda n_,i: n_(enc(i))[:,0]
    else:
        net=Net(env.R,1,W); enc=lambda i: env.enc(X[i]); run=lambda n_,i: n_(enc(i))[:,0]
    import copy; avg=copy.deepcopy(net); opt=torch.optim.Adam(net.parameters(),lr=1e-3); g=torch.Generator().manual_seed(1000+seed); t0=time.time(); i=0
    def report():
        if kind=='tied': avg.freeze()
        with torch.inference_mode(): y=torch.cat([run(avg,j) for j in torch.arange(len(X)).split(50000)]).double()+K/2
        if kind=='tied': avg.w=None
        ex=float((w*(y-torch.nan_to_num(best))**2)[seen].sum()); print(f'{kind} W={W} seed={seed} params={sum(p.numel() for p in net.parameters())} steps={i} {time.time()-t0:.0f}s exact error {L+ex:.5f} floor {L:.5f} above floor {ex:.5f} ({100*ex/L:.3f}%)',quality(y,D,N),flush=True)
    marks={steps>>j for j in range(8)}
    while i<steps:
        s=torch.zeros(1000,dtype=torch.long); last=None; A=[]
        for _ in range(K):
            m=torch.randint(0,NM,(1000,),generator=g) if last is None else torch.randint(0,NM-1,(1000,),generator=g)
            if last is not None: m+=m>=env.inv[last]
            s=N[s,m]; last=m; A.append(s)
        s=torch.cat(A); t=torch.arange(1,K+1).repeat_interleave(1000).float()
        for j in torch.randperm(len(s),generator=g).split(2600):
            for q in opt.param_groups: q['lr']=1e-6+(1e-3-1e-6)*(.5+.5*math.cos(math.pi*i/steps))
            l=((run(net,s[j])+K/2-t[j])**2).mean(); opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(),50.); opt.step(); i+=1
            with torch.no_grad(): torch._foreach_lerp_(list(avg.parameters()),list(net.parameters()),1-min(.999,i/(i+10)))
            if i in marks: report()
            if i>=steps: break
