"""Stage 0 of the hidden-pieces test: the 2x2, where the exact truth is known for all 3,674,160 positions. Same arms as hidden.py.
python hidden2.py seed steps width      runs the arms one after another (env ARMS, default the four of the test)
Added later, because `hidden` and `fixed` hide PLACES (what sits in some slots is not shown), not pieces, and what is left does not tell where the wanted pieces are:
  pieces  a lesson shows where a random set of pieces is and nothing about the others; the answer is still the scramble length
  exact   the same lessons as `pieces`, answered with the exact distance of the visible pieces"""
from floor2 import *
import copy
seed,steps,W=map(int,sys.argv[1:4]); K=14; torch.set_num_threads(int(os.environ.get('TH',4))); env=Env(2); X,D,N=table(env); w,best,L,seen=exact(env,N,K); R=env.R; HID=R*24+torch.arange(R); E_=env.enc(X)
ARMS=os.environ.get('ARMS','whole,hidden,half,fixed').split(','); P2=2**torch.arange(R)
sg=torch.sign(torch.tensor(env.pts)).long(); PO=torch.tensor([next((j for j in range(R) if (sg[env.ref[j]]==sg[l]).all()),R) for l in range(24)]); CP=PO[E_-torch.arange(R)*24]; assert CP.max()<R      # which piece sits in each slot
if 'exact' in ARMS and os.path.exists('/tmp/ds2.npy'): DS=torch.from_numpy(np.load('/tmp/ds2.npy',mmap_mode='c'))
elif 'exact' in ARMS:      # for every set of visible pieces: how far is every position from having just those pieces home (walking outwards from all such positions)
    home=(E_==E_[int((D==0).nonzero()[0,0])]); t0=time.time(); DS=torch.zeros(2**R,len(X),dtype=torch.uint8); Nl=N.long()
    for b in range(1,2**R-1):
        q=DS[b]; q.fill_(255); v=(torch.tensor(b)//P2)%2==1; fr=home[:,v].all(1).nonzero()[:,0]; q[fr]=0; d=0
        while len(fr):
            d+=1
            for m in range(NM): y=Nl[fr,m]; y=y[q[y]==255]; q[y]=d
            fr=(q==d).nonzero()[:,0]
    print('tables',round(time.time()-t0),'s  largest distance by number of visible pieces',[int(max(DS[b].max() for b in range(1,2**R-1) if bin(b).count('1')==k)) for k in range(1,R)],'never above the whole:',bool((DS[1:-1].max(0).values<=D).all()),flush=True); np.save('/tmp/ds2.npy',DS.numpy())
for arm in ARMS:
    torch.manual_seed(seed); net=Net(R+1,1,W); avg=copy.deepcopy(net); opt=torch.optim.Adam(net.parameters(),lr=1e-3); g=torch.Generator().manual_seed(10**6+seed); gm=torch.Generator().manual_seed(2*10**6+seed); i=0; t0=time.time(); sig=0
    while i<steps:
        s=torch.zeros(1000,dtype=torch.long); last=None; A=[]
        for _ in range(K):
            m=torch.randint(0,NM if last is None else NM-1,(1000,),generator=g)
            if last is not None: m+=m>=env.inv[last]
            s=N[s,m]; last=m; A.append(s)
        s=torch.cat(A); t=torch.arange(1,K+1).repeat_interleave(1000).float(); B=len(s); sig=(sig*31+int(s.sum()))%10**9
        on=torch.rand(B,generator=gm)<.5; vis=torch.randint(1,R,(B,1),generator=gm); h=torch.rand(B,R,generator=gm).argsort(1)>=vis
        if arm=='fixed': h=(torch.arange(R)>=4).expand(B,R)
        for j in torch.randperm(B,generator=g).split(2600):
            for q in opt.param_groups: q['lr']=1e-6+(1e-3-1e-6)*(.5+.5*math.cos(math.pi*i/steps))
            x=E_[s[j]]
            if arm in ('hidden','fixed'): x=torch.where(h[j]&on[j][:,None],HID,x)
            if arm in ('pieces','exact'): x=torch.where(h[j].gather(1,CP[s[j]])&on[j][:,None],HID,x)
            tj=t[j]
            if arm=='exact': b=((~h[j]).long()*P2).sum(1); tj=torch.where(on[j],DS[b,s[j]].float(),tj)
            if arm=='half': k=~on[j]; j=j[k]; x=x[k]
            l=((net(x)[:,0]+K/2-(t[j] if arm=='half' else tj))**2).mean(); opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(),50.); opt.step(); i+=1
            with torch.no_grad(): torch._foreach_lerp_(list(avg.parameters()),list(net.parameters()),1-min(.999,i/(i+10)))
            if i>=steps: break
    with torch.inference_mode(): y=torch.cat([avg(x)[:,0] for x in E_.split(100000)]).double()+K/2
    ex=float((w*(y-torch.nan_to_num(best))**2)[seen].sum()); print('RESULT',json.dumps(dict(stage=0,arm=arm,seed=seed,W=W,steps=i,sec=round(time.time()-t0),floor=round(L,5),above_floor=round(ex,5),same_lessons=sig,**quality(y,D,N))),flush=True)
