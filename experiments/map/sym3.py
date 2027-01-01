# 3x3 (outer quarter turns). tied=1: the network is built from the cube's own 96 symmetries (48 rotations/mirrors x "run it backwards")
import sys,os,time,math,json; ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); sys.path.insert(0,ROOT)
import numpy as np, torch
from cubes import NCube
c=NCube(3,mid=False); PERM=torch.tensor(c.perm); S=48; AT=torch.arange(S)
K=26; INVM=torch.tensor(c.inv)
lab=np.arange(48)%24; fam=np.arange(48)//24
# x = slot*24+occupant. symmetry actions on x
sy=c.sym(); XG=[]
slot=np.repeat(np.arange(48),24); occ=np.tile(np.arange(24),48); hom=fam[slot]*24+occ
for inv in (0,1):
    for h in range(48):
        a,b=sy[h][slot],sy[h][hom]
        if inv: a,b=b,a
        XG.append(a*24+b%24)
XG=np.array(XG); G=96; key={x.tobytes():i for i,x in enumerate(XG)}
GM=np.array([[key[XG[a][XG[b]].tobytes()] for b in range(G)] for a in range(G)])   # a*b = first b then a
GI=np.array([int(np.flatnonzero(GM[a]==key[np.arange(1152).tobytes()])[0]) for a in range(G)])
# piece tables: 20 pieces x 24 states -> the slots that carry it. Use one reference slot per cubie, its occupant fixes the others.
cub={}; 
for i in range(48): cub.setdefault(tuple(c.cub[i]),[]).append(i)
REF=np.array([v[0] for v in cub.values()]); P=20
# for reference slot and occupant o (sticker), the other slots' occupants: rotation that carries home sticker o -> ref slot
from cubes import H48
R24=[np.array([c.index[tuple(h@p)] for p in c.pts]) for h in H48[:24]]
TRI=np.zeros((P,24,3),int)-1
for p,v in enumerate(cub.values()):
    f=fam[v[0]]
    for o in range(24):
        r=next(r for r in R24 if r[f*24+o]==v[0]); ri=np.argsort(r)
        for j,sl in enumerate(v): TRI[p,o,j]=sl*24+ri[sl]%24
TRI[TRI<0]=1152
REFt=torch.tensor(REF); TRIt=torch.tensor(TRI).view(-1,3); OFF=torch.arange(P)*24
def enc(s): return s[:,REFt]+OFF          # B x 20 lookup ids
SOL=torch.tensor(c.solved)
H=torch.from_numpy(np.random.default_rng(3).integers(-2**62,2**62,(P,24))).view(-1)
def walks(n):
    s=SOL.repeat(n,1).to(torch.uint8); last=None; out=[]
    for _ in range(K):
        if last is None: m=torch.randint(0,12,(n,))
        else: m=torch.randint(0,11,(n,)); m+=m>=INVM[last]
        s=s.gather(1,PERM[m]); last=m; out.append(s)
    return torch.cat(out),torch.arange(1,K+1).repeat_interleave(n).float()
class Net(torch.nn.Module):
    def __init__(s,W,tied,blocks=2):
        super().__init__(); s.W,s.tied=W,tied; L=2*blocks; s.L=L
        pr=torch.nn.Parameter
        if tied:
            C=s.C=W//G; s.e=pr(torch.randn(C,1152)*48**-.5); s.k=torch.nn.ParameterList([pr((torch.rand(C,C,G)*2-1)*W**-.5) for _ in range(L)])
            s.b=pr(torch.zeros(L+1,C)); s.o=pr((torch.rand(C)*2-1)*W**-.5)
            s.register_buffer('ix',torch.tensor(XG[GI]),persistent=False); s.register_buffer('ik',torch.tensor(GM[GI]),persistent=False)
        else:
            s.e=pr(torch.randn(W,480)*20**-.5); s.k=torch.nn.ParameterList([pr((torch.rand(W,W)*2-1)*W**-.5) for _ in range(L)]); s.b=pr(torch.zeros(L+1,W)); s.o=pr((torch.rand(W)*2-1)*W**-.5)
        s.c=pr(torch.tensor(13.5))
    def build(s):
        if not s.tied: return s.e.T,[k for k in s.k],s.b,s.o,s.c
        e=s.e[:,s.ix]                                # C x G x 1152
        e=torch.cat([e.reshape(s.W,1152),torch.zeros(s.W,1)],1); E=e[:,TRIt].sum(2).T   # 480 x W ; hidden order (c,g)
        Ks=[k[:,:,s.ik].permute(0,2,1,3).reshape(s.W,s.W) for k in s.k]
        ex=lambda b: b[...,None].expand(*b.shape,G).reshape(*b.shape[:-1],s.W)
        return E,Ks,ex(s.b),ex(s.o),s.c
    def run(s,w,x):
        E,Ks,b,o,c_=w; h=torch.relu(torch.nn.functional.embedding_bag(x,E,mode='sum')+b[0])
        with torch.autocast('cpu',torch.bfloat16,enabled=BF):
            for i in range(0,s.L,2):
                t=torch.relu(torch.nn.functional.linear(h,Ks[i],b[i+1])); h=torch.relu(h+torch.nn.functional.linear(t,Ks[i+1],b[i+2]))
        return h.float()@o+c_
    def forward(s,x): return s.run(s.build(),x)
BF=True
# search
T=torch.zeros(P*24,12,dtype=torch.long)          # piece-id tables of moves, on lookup ids
@torch.inference_mode()
def beam(f,start,W,maxd=45,ch=32768):
    s=start; par=[]; hs=(SOL[REFt]+OFF); hsol=H[hs].sum(); seen=H[enc(s)].sum(1); sc=0
    for d in range(maxd):
        c_=s[:,PERM].reshape(-1,S); e=enc(c_); hh=H[e].sum(1); hit=(hh==hsol).nonzero()
        if len(hit):
            i=int(hit[0]); path=[i%12]; i//=12
            for p in reversed(par): path.append(int(p[i])%12); i=int(p[i])//12
            return path[::-1],sc
        ks,od=hh.sort(); new=torch.ones(len(ks),dtype=torch.bool); new[1:]=ks[1:]!=ks[:-1]; new&=seen[torch.searchsorted(seen,ks).clamp(max=len(seen)-1)]!=ks
        ix=od[new]; v=torch.cat([f(e[ix[i:i+ch]]) for i in range(0,len(ix),ch)]); sc+=len(ix)
        kp=ix[v.topk(W,largest=False).indices] if len(ix)>W else ix
        par.append(kp.int()); s=c_[kp]; seen=torch.cat([seen,hh[kp]]).sort().values
    return None,sc
NM=c.names; MAP={}
for i,(a,l,d) in enumerate(c.moves): MAP[i]=(a,l,d)
def parse(sc):
    """scramble in R U F L D B names -> move list. d=0 is the rotation q; clockwise sense fixed below"""
    out=[]
    for t in sc.split():
        a='RUF'.find(t[0]); l=0
        if a<0: a='LDB'.find(t[0]); l=2
        want=t.endswith("'")
        # engine: clockwise seen from + side is one sense; for L,D,B clockwise (seen from their own side) is the other
        d=int(want) ^ int(l==2) ^ CW[a]
        out.append(next(i for i,m in MAP.items() if m==(a,l,d)))
    return out
# which of q / q^T is clockwise seen from the + side: clockwise about +x sends y -> -z
CW=[]
for a in range(3):
    n=np.eye(3,dtype=int)[a]; u=np.eye(3,dtype=int)[(a+1)%3]
    q=next(h for h in H48[1:24] if (h@n==n).all() and (h@h@h@h==np.eye(3)).all() and not (h@h==np.eye(3)).all())
    CW.append(0 if (q@u==-np.eye(3,dtype=int)[(a+2)%3]).all() else 1)
def cubes100():
    B=json.load(open(ROOT+'/benchmarks/3x3-optimal.json')); out=[]
    for b in B:
        s=SOL.clone().to(torch.uint8)
        for m in parse(b['scramble']): s=s[PERM[m]]
        out.append((s[None],b['optimal'],b['at_least'],b['solution']))
    return out
def test(net,n,W):
    with torch.no_grad(): w=net.build()
    L=[];t=time.time();sc=0
    for s,o,al,_ in cubes100()[:n]:
        p,k=beam(lambda x:net.run(w,x),s,W); sc+=k; L.append((len(p) if p else None,al))
    ok=[a for a,_ in L if a]; return dict(W=W,solved=len(ok),of=n,avg=np.mean(ok) if ok else None,gap=np.mean([a-b for a,b in L if a]) if ok else None,sec=time.time()-t,evals=sc)
if __name__=='__main__':
    tied,W,mins,th=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); torch.set_num_threads(th); torch.manual_seed(int(os.environ.get('SEED',0)))
    # self-check: known solutions solve the cubes under this move naming
    bad=0
    for s,o,al,sol in cubes100()[:20]:
        for m in parse(sol): s=s[:,PERM[m]]
        bad+=int((s!=SOL).any())
    assert bad==0
    net=Net(W,tied)
    if tied:    # symmetric copies must get the same value
        x=walks(4)[0][-8:].long(); v=net(enc(x)); 
        h=sy[7]; y=torch.empty_like(x); hh=torch.tensor(h); y[:,hh]=(hh[(x+torch.arange(48)//24*24)])%24; assert torch.allclose(net(enc(y)),v,atol=.1),(v,net(enc(y)))
        z=torch.empty_like(x); f=torch.arange(48)//24*24; z.scatter_(1,x+f,(torch.arange(48)%24).expand(len(x),48)); assert torch.allclose(net(enc(z)),v,atol=.1)
    print('params',sum(p.numel() for p in net.parameters()),flush=True)
    opt=torch.optim.Adam(net.parameters(),lr=1e-3); avg=Net(W,tied); avg.load_state_dict(net.state_dict()); t0=time.time(); n=0; L=[]; BS=2600; lr0=float(os.environ.get('LR','1e-3'))
    while (el:=time.time()-t0)<mins*60:
        for g in opt.param_groups: g['lr']=lr0*(.5+.5*math.cos(math.pi*min(1,el/mins/60)))+1e-5
        x,y=walks(1000); x=enc(x.long())
        for j in torch.randperm(len(x)).split(BS):
            l=((net(x[j])-y[j])**2).mean(); opt.zero_grad(); l.backward(); opt.step(); n+=1; L.append(l.item())
            with torch.no_grad(): torch._foreach_lerp_(list(avg.parameters()),list(net.parameters()),1-min(.999,n/(n+10)))
        if n%500<10: print(round(el),n,round(np.mean(L[-500:]),3),flush=True)
    print(f'tied={tied} W={W} steps={n} loss={np.mean(L[-1000:]):.3f}',test(avg,int(os.environ.get('NC',20)),1024),flush=True)
    torch.save(avg.state_dict(),f'sym3_{tied}_{W}.pt')
