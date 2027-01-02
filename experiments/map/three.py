"""3x3, outer quarter turns: the ideas that won on their own, as switches of one trainer, to see which gains add up.
python three.py flags minutes width      flags, any of:
  s  symmetry      the network is built from the cube's 48 turns/mirrors (width = 48*k)
  p  partner       every corner sticker tells where the two edge stickers are that belong beside it on its face
  c  scan          exact distances of every turned/mirrored copy of one group of 6 edges, out of one table
  h  hidden        half of the lessons show only the 6 edges of one group; answers for all 12 moves are exact
  2  (with h)      only the answers for the last and the next move, as in the first test of hidden pieces
  -  none of them
env: K scramble length, SEED, TH, NC test cubes, WS search widths, INIT, TOTAL (minutes over all legs), NAME, LV weight of 'how far' against 'which way' (not with h)"""
from uni import *
import sym3 as q3, copy
E_=os.environ.get; F=torch.nn.functional; PERM=q3.PERM; sy=np.array(q3.sy); fam=q3.fam; AR24=torch.arange(24)
class Cube(Env):
    """centres stay still, 48 stickers"""
    def __init__(s):
        s.S=48; s.M=12; s.perm=PERM; s.sol=q3.SOL.to(torch.uint8); s.inv=q3.INVM; s.ref=q3.REFt; s.R=20; s.off=torch.arange(20)*24; s.H=q3.H
    def hash(s,x): return s.H[x[:,s.ref].long()+s.off].sum(1)
MP=np.zeros((48,12),int); pb={PERM[m].numpy().tobytes():m for m in range(12)}
for h in range(48):
    for m in range(12): p=np.empty(48,int); p[sy[h]]=sy[h][PERM[m].numpy()]; MP[h,m]=pb[p.tobytes()]
# partners: a corner sticker and the two edge stickers that touch it on the same face
pts=q3.c.pts; face=[int(np.abs(p).argmax())*2+int(p[np.abs(p).argmax()]<0) for p in pts]; cub=q3.c.cub
near=lambda j:[e for e in range(24,48) if face[e]==face[j] and sum(abs(int(a)-int(b)) for a,b in zip(cub[e],cub[j]))==min(sum(abs(int(a)-int(b)) for a,b in zip(cub[i],cub[j])) for i in range(24,48) if face[i]==face[j])]
n0=near(0); assert len(n0)==2 and all(len(near(j))==2 for j in range(24)); PAIR=np.full((2,24),-1); SIDE=np.zeros(48,int)
for h in range(48):
    a,b=sy[h][n0[0]]-24,sy[h][n0[1]]-24; j=sy[h][0]
    if h and PAIR[0,j]>=0: SIDE[h]=int(PAIR[0,j]!=a)
    else: PAIR[0,j],PAIR[1,j]=a,b
# (a mirror swaps the two sides; which side is which is fixed by the 24 turns)
rot=[h for h in range(48) if round(np.linalg.det(H48[h]))==1]; PAIR[:]=-1
for h in rot: j=sy[h][0]; PAIR[0,j],PAIR[1,j]=sy[h][n0[0]]-24,sy[h][n0[1]]-24
for h in range(48):
    k=int(sy[h][24+PAIR[0,0]]-24!=PAIR[0,sy[h][0]]); SIDE[h]=k
    for j in range(24):
        for z in (0,1): assert sy[h][24+PAIR[z,j]]-24==PAIR[z^k,sy[h][j]]
PAIRt=torch.tensor(PAIR)
class Scan:
    def __init__(s,want=24):
        pc={}; [pc.setdefault(tuple(cub[j]),[]).append(j) for j in range(24,48)]; P=list(pc); own={j:P.index(tuple(cub[j])) for j in range(24,48)}; ref=[min(pc[p]) for p in P]; g=np.random.default_rng(1); best=None
        for _ in range(2000):        # a group of 6 edges with `want` different turned copies, spread over the cube
            A=sorted(g.choice(12,6,replace=False)); sets={}
            for h in range(48): sets.setdefault(frozenset(own[sy[h][ref[a]]] for a in A),h)
            if len(sets)==want: best=(A,sets); break
        A,sets=best; s.st=[ref[a] for a in A]; s.views=list(sets.values()); s.n=len(s.views); names=list(sets)
        s.act=np.array([[names.index(frozenset(own[sy[g_][pc[P[e]][0]]] for e in S)) for S in names] for g_ in range(48)])     # where each symmetry sends each view
        s.inn=torch.zeros(s.n,48,dtype=torch.bool)
        for i,S in enumerate(names):
            for j in range(24,48): s.inn[i,j]=own[j] in S
        cache=E_('SCAN','/tmp/scan%d.pt'%want); n3=24**3
        if os.path.exists(cache): s.T,s.ar=torch.load(cache)
        else:
            mv=[np.argsort(PERM[m].numpy())[24:]-24 for m in range(12)]; d=np.unravel_index(np.arange(n3),(24,)*3); m3=torch.tensor(np.array([t[d[0]]*576+t[d[1]]*24+t[d[2]] for t in mv])); T=torch.full((24**6,),255,dtype=torch.uint8); home=0
            for a in s.st: home=home*24+a-24
            fr=torch.tensor([home]); T[fr]=0; s.ar=[1]; k=0
            while len(fr):
                k+=1; new=[]
                for m in range(12):
                    for f in fr.split(4000000): y=m3[m][f//n3]*n3+m3[m][f%n3]; y=y[T[y]==255]; T[y]=k; new.append(y)
                fr=torch.unique(torch.cat(new)) if k<4 else (T==k).nonzero()[:,0]
                if len(fr): s.ar.append(len(fr))
            s.T=T; tmp=cache+str(os.getpid()); torch.save((T,s.ar),tmp); os.replace(tmp,cache)
        s.lab=torch.tensor(np.array([[sy[h][a]-24 for a in s.st] for h in s.views])); iv=np.array([np.argsort(sy[h])[24:]-24 for h in s.views]); s.iv=torch.tensor(iv); s.pw=torch.tensor([24**(5-i) for i in range(6)]); s.vo=(torch.arange(s.n)*24)[:,None]
    def pos(s,x): e=x[:,24:].long(); return torch.empty_like(e).scatter_(1,e,AR24.expand(len(x),24))
    def __call__(s,x): p=s.pos(x)[:,s.lab.view(-1)].view(len(x),s.n,6); return s.T[(s.iv.view(-1)[p+s.vo]*s.pw).sum(2)].long()
    def one(s,x,v): return s.T[(s.iv[v].gather(1,s.pos(x).gather(1,s.lab[v]))*s.pw).sum(1)].long()
class Tokens:
    """what the network reads; the last id means 'hidden'"""
    def __init__(s,flags,scan=None):
        s.p,s.c='p' in flags,'c' in flags; s.scan=scan; s.T=48+48*s.p+(scan.n if s.c else 0); s.off=torch.arange(s.T)*24; s.pad=s.T*24; X=[]
        for h in range(48):
            x=np.zeros(s.T*24,int); t=48
            for j in range(48): x[j*24:j*24+24]=sy[h][j]*24+sy[h][fam[j]*24+np.arange(24)]%24
            if s.p:
                for z in (0,1):
                    for j in range(24): x[(48+z*24+j)*24:(49+z*24+j)*24]=(48+(z^SIDE[h])*24+sy[h][j])*24+sy[h][24:]-24
                t=96
            if s.c:
                for v in range(scan.n): x[(t+v)*24:(t+v+1)*24]=(t+scan.act[h][v])*24+np.arange(24)
            X.append(x)
        s.X=np.array(X)
    def __call__(s,x):
        o=[x.long()]
        if s.p: c=o[0][:,:24]; e=o[0][:,24:]; pos=torch.empty_like(e).scatter_(1,e,AR24.expand(len(x),24)); o+=[pos.gather(1,PAIRt[0][c]),pos.gather(1,PAIRt[1][c])]
        if s.c: o.append(s.scan(x))
        return torch.cat(o,1)+s.off
    def show(s,x,v):
        """only the 6 edges of group v"""
        y=x.long()+torch.arange(48)*24; keep=s.scan.inn[v].gather(1,x.long()+24*torch.tensor(fam)); return torch.cat([torch.where(keep,y,s.pad),torch.full((len(x),s.T-48),s.pad)],1)
class Nt(torch.nn.Module):
    def __init__(s,tk,W,sym,blocks=2):
        super().__init__(); P=torch.nn.Parameter; s.W,s.sym,s.L,s.V=W,sym,2*blocks,tk.T*24; n=s.n=48 if sym else 1; C=s.C=W//n; assert C*n==W
        s.e=P(torch.randn(C,s.V)*tk.T**-.5); s.k=torch.nn.ParameterList([P((torch.rand(C,C,n)*2-1)*W**-.5) for _ in range(s.L)]); s.b=P(torch.zeros(s.L+1,C)); s.o=P(torch.zeros(C,12)); s.c=P(torch.zeros(1)); s.pad=s.V
        if sym:
            X=tk.X; key={x.tobytes():i for i,x in enumerate(X)}; assert len(key)==48; mul=np.array([[key[X[a][X[b]].tobytes()] for b in range(48)] for a in range(48)]); e=key[np.arange(s.V).tobytes()]; gi=np.array([int(np.flatnonzero(mul[a]==e)[0]) for a in range(48)])
            s.register_buffer('ix',torch.tensor(X[gi]).reshape(-1),persistent=False); s.register_buffer('ik',torch.tensor(mul[gi]).reshape(-1),persistent=False); s.register_buffer('im',torch.tensor(MP[gi]).reshape(-1),persistent=False)
    w=None
    def build(s):
        n,C,W=s.n,s.C,s.W
        if s.sym: E=s.e.index_select(1,s.ix).view(W,s.V).T; Ks=[k.index_select(2,s.ik).view(C,C,n,n).permute(0,2,1,3).reshape(W,W) for k in s.k]; O=s.o.index_select(1,s.im).view(W,12).T
        else: E=s.e.T; Ks=[k[:,:,0] for k in s.k]; O=s.o.T
        return torch.cat([E,torch.zeros(1,W)]),Ks,s.b.repeat_interleave(n,1),O.contiguous(),s.c
    def forward(s,x):
        E,Ks,b,O,c=s.w or s.build(); h=torch.relu(F.embedding_bag(x,E,mode='sum')+b[0])
        with torch.autocast('cpu',torch.bfloat16):
            for i in range(0,s.L,2): h=torch.relu(h+F.linear(torch.relu(F.linear(h,Ks[i],b[i+1])),Ks[i+1],b[i+2]))
            y=F.linear(h,O)
        return y.float()+c
    def freeze(s):
        with torch.no_grad(): s.w=s.build()
        return s
if __name__=='__main__':
    LV=float(E_('LV',1)); flags,mins,W=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); K=int(E_('K',22)); seed=int(E_('SEED',0)); torch.set_num_threads(int(E_('TH',4))); torch.manual_seed(seed); env=Cube(); H='h' in flags; sc=Scan() if H or 'c' in flags else None; tk=Tokens(flags,sc); env.enc=tk; name=E_('NAME',f'three_{flags}_{W}_{seed}')
    net=Nt(tk,W,'s' in flags); avg=copy.deepcopy(net); opt=torch.optim.Adam(net.parameters(),lr=1e-3); i0=0; done=0.
    if E_('INIT'): z=torch.load(E_('INIT')); net.load_state_dict(z['net']); avg.load_state_dict(z['avg']); opt.load_state_dict(z['opt']); i0,done=z['steps'],z['mins']; torch.manual_seed(seed+10**6+i0)
    total=float(E_('TOTAL',done+mins)); env.atlas(2000000); t0=time.time(); i=0; L=[]; LH=[]; os.makedirs('out',exist_ok=True); tl=t0
    print(name,'weights',sum(p.numel() for p in net.parameters()),'tokens',tk.T,'scan',sc and (sc.n,sc.ar),'atlas',env.ar,flush=True)
    while (el:=time.time()-t0)<mins*60:
        for g in opt.param_groups: g['lr']=2e-5+(1e-3-2e-5)*(.5+.5*math.cos(math.pi*min(1,(done+el/60)/total)))
        x,t,la,nx=env.walk(1000,K); bk=env.inv[la]; tf=t.float(); n=len(x); a=torch.zeros(n,12); m=torch.zeros(n,12); r=torch.arange(n); a[r,bk]=tf-1; m[r,bk]=1; a[r,nx]=tf+1; m[r,nx]=1; y=tk(x)
        if H:
            on=torch.rand(n)<.5; v=torch.randint(0,sc.n,(n,)); i_=on.nonzero()[:,0]; y[i_]=tk.show(x[i_],v[i_]); ch=x[i_][:,PERM].reshape(-1,48); d=sc.one(ch,v[i_].repeat_interleave(12)).view(-1,12).float(); a[i_]=d
            if '2' not in flags: m[i_]=1
        else: on=torch.zeros(n,dtype=torch.bool)
        m/=m.sum(1,keepdim=True)
        for j in torch.randperm(n).split(2600):
            er=net(y[j])+K/2-a[j]
            if LV==1: l=((er**2)*m[j]).sum(1)
            else: q=torch.arange(len(j)); e1,e2=er[q,bk[j]],er[q,nx[j]]; l=LV*((e1+e2)/2)**2+((e1-e2)/2)**2        # less weight on 'how far', the same on 'which way'
            opt.zero_grad(); l.mean().backward(); torch.nn.utils.clip_grad_norm_(net.parameters(),50.); opt.step(); i+=1; l=l.detach(); o=on[j]; L.append(l[~o].mean().item()); LH.append(l[o].mean().item() if H else 0.)
            with torch.no_grad(): torch._foreach_lerp_(list(avg.parameters()),list(net.parameters()),1-min(.9995,(i0+i)/(i0+i+10)))
        if time.time()-tl>mins*6: tl=time.time(); print(f'  {el:.0f}s step {i0+i} loss {np.mean(L[-500:]):.4f} hidden {np.mean(LH[-500:]):.4f}',flush=True)
    torch.save(dict(net=net.state_dict(),avg=avg.state_dict(),opt=opt.state_dict(),steps=i0+i,mins=done+mins,flags=flags,W=W,K=K),f'out/{name}.pt'); avg.freeze(); C=q3.cubes100()[:int(E_('NC',100))]
    print(f'{name} steps={i0+i} loss={np.mean(L[-1000:]):.3f} hidden={np.mean(LH[-1000:]):.3f}',flush=True)
    for w in eval(E_('WS','(4096,16384)')):
        t=time.time(); R=[]
        for x,o,al,_ in C:
            b,_=beam(env,avg,'Q',x,w,45); y=x
            if b:
                for m in b[1]: y=y[:,PERM[m]]
                assert (y==env.sol).all()
            R.append((b[0] if b else None,al))
        ok=[b for b,_ in R if b]; print(f'RESULT {name} W={w} solved {len(ok)}/{len(R)} avg {np.mean(ok) if ok else None} above best known {np.mean([b-a for b,a in R if b]) if ok else None} {time.time()-t:.0f}s',flush=True)
