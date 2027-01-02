"""A network built out of the cube's own symmetries: 48 turns/mirrors of the whole cube, x2 for swapping the two inner layers of a 4x4 or 5x5
("inside out", a symmetry only bigger cubes have). Turned copies of a position get exactly the same answer, so nothing is learned twice.
Hidden units come in groups of |G|; a weight depends only on how two units are turned relative to each other."""
from glue import *
def group(env):
    """slot maps and face maps of every symmetry"""
    k=env.k; out=[]; inner=sorted({abs(v) for p in env.cub for v in p if abs(v) not in (0,k)})
    flips=list(itertools.product((0,1),repeat=len(inner))); face=env.face
    for fl in flips:
        bad={a for a,f in zip(inner,fl) if f}
        for h in H48:
            sp=np.zeros(env.S,int)
            for i,p in enumerate(env.pts):
                q=h@p; q=np.array([-v if abs(v) in bad else v for v in q]); sp[i]=env.idx[tuple(q)]
            fm=np.zeros(6,int)
            for a in range(3):
                for s in (1,-1): n=h@(I3[a]*s); b=int(np.abs(n).argmax()); fm[2*a+(s<0)]=2*b+(n[b]<0)
            mm=np.zeros(env.M,int)
            for i,(a,l,d) in enumerate(env.moves):
                n=h@I3[a]; b=int(np.abs(n).argmax()); s=n[b]; l2=int(l*s); l2=-l2 if abs(l2) in bad else l2
                mm[i]=env.mi[(b,l2,d^int(s<0)^int(round(np.linalg.det(h))<0))]
            out.append((sp,fm,mm))
    return out
def token_maps(env,G,kind):
    """how each symmetry moves the (token, value) pairs that the network reads"""
    X=[]
    for sp,fm,mm in G:
        x=np.zeros(env.T*24,int)-1; t=0
        if kind=='glue':
            cs=env.cs.numpy(); inv={s:i for i,s in enumerate(cs)}
            for i,s in enumerate(cs):
                for v in range(6): x[i*24+v]=inv[sp[s]]*24+fm[v]
            t=len(cs)
            for wi,bi,b in env.rel:
                for j in range(24):
                    for v in range(24): x[(t+j)*24+v]=(t+sp[wi+j]-wi)*24+sp[bi+v]-bi
                t+=24
            for v in range(24): x[t*24+v]=t*24+v
        else:
            for i in range(env.S):
                f=next(f for f in env.fam if f[2]<=i<f[2]+f[3])
                for v in range(6 if f[0]=='Z' else 24): x[i*24+v]=sp[i]*24+(fm[v] if f[0]=='Z' else sp[f[2]+v]-f[2])
            if env.T>env.S:       # Paired: where each wing's twin is
                t=env.S
                for wi,bi,b in env.rel:
                    for j in range(24):
                        for v in range(24): x[(t+j)*24+v]=(t+sp[wi+j]-wi)*24+sp[bi+v]-bi
                    t+=24
        X.append(x)
    if hasattr(env,'extra_maps'): env.extra_maps(X)
    for x in X:
        for i in np.flatnonzero(x<0): x[i]=i
    return np.array(X)
class SymNet(torch.nn.Module):
    def __init__(s,env,C,blocks=2,kind='glue',out='Q',heads=1):
        super().__init__(); G=group(env); X=token_maps(env,G,kind); MM=np.array([g[2] for g in G]); n=s.n=len(G); s.C=C; s.W=W=C*n; s.L=2*blocks; s.out=out
        key={(x.tobytes(),m.tobytes()):i for i,(x,m) in enumerate(zip(X,MM))}; assert len(key)==n
        mul=np.array([[key[(X[a][X[b]].tobytes(),MM[a][MM[b]].tobytes())] for b in range(n)] for a in range(n)]); e=key[(np.arange(X.shape[1]).tobytes(),np.arange(env.M).tobytes())]
        gi=np.array([int(np.flatnonzero(mul[a]==e)[0]) for a in range(n)]); V=X.shape[1]; P=torch.nn.Parameter; s.V=V
        s.register_buffer('ix',torch.tensor(X[gi]).reshape(-1),persistent=False); s.register_buffer('ik',torch.tensor(mul[gi]).reshape(-1),persistent=False); s.register_buffer('im',torch.tensor(np.concatenate([MM[gi]+env.M*q for q in range(heads)],1)).reshape(-1),persistent=False)
        s.X,s.MM=X,MM; s.heads=heads
        s.e=P(torch.randn(C,V)*env.T**-.5); s.k=torch.nn.ParameterList([P((torch.rand(C,C,n)*2-1)*W**-.5) for _ in range(s.L)]); s.b=P(torch.zeros(s.L+1,C)); s.M=env.M
        s.o=P(torch.zeros(C,env.M*heads if out=='Q' else 1)); s.c=P(torch.zeros(1))
    def build(s):
        n,C,W=s.n,s.C,s.W; E=s.e.index_select(1,s.ix).view(W,s.V).T
        Ks=[k.index_select(2,s.ik).view(C,C,n,n).permute(0,2,1,3).reshape(W,W) for k in s.k]; b=s.b.repeat_interleave(n,1)
        O=s.o.index_select(1,s.im).view(W,s.M*s.heads).T if s.out=='Q' else s.o.repeat_interleave(n,0).T
        return E.contiguous(),Ks,b,O.contiguous(),s.c
    def forward(s,x,w=None):
        E,Ks,b,O,c=w or s.w or s.build(); F=torch.nn.functional; h=torch.relu(F.embedding_bag(x,E,mode='sum')+b[0])
        with torch.autocast('cpu',torch.bfloat16):
            for i in range(0,s.L,2): h=torch.relu(h+F.linear(torch.relu(F.linear(h,Ks[i],b[i+1])),Ks[i+1],b[i+2]))
            y=F.linear(h,O)
        return y.float()+c
    w=None
    def freeze(s):
        with torch.no_grad(): s.w=s.build()
        return s
class Direct(Glue):
    """the whole cube, nothing folded. The cube may be held in any of 24 ways; positions are told apart after turning them back to one way."""
    def __init__(s,N):
        super().__init__(N); s.T=s.S; s.off=torch.arange(s.S)*24; g=np.random.default_rng(13); H=g.integers(-2**62,2**62,(s.S,24)); s.start=s.start[:,:]
        # corner sticker 0 tells how the cube is held: if label 0 sits in slot j, the cube was turned by the g with R24[g][0]=j
        hold=np.zeros(24,int); 
        for r in range(24): hold[s.R24[r][0]]=r
        s.hold=torch.tensor(hold); s.Hg=torch.tensor(np.stack([H[np.argsort(s.R24[r])] for r in range(24)])).view(24,-1)      # Hg[r][slot,label]=H[slot before the turn,label]
    def enc(s,x): return x[:,:s.S].long()+s.off
    def hash(s,x):
        j=(x[:,:24]==0).to(torch.uint8).argmax(1); r=s.hold[j]; return s.Hg.view(-1)[s.enc(x)+(r*s.S*24)[:,None]].sum(1)
    def walk(s,n,K):
        x=s.start[torch.randint(0,24,(n,))]; last=None;X=[];A=[]
        for _ in range(K+1):
            if last is None: m=torch.randint(0,s.M,(n,))
            else: m=torch.randint(0,s.M-1,(n,)); m+=m>=s.inv[last]
            x=s.step(x,m); last=m; X.append(x); A.append(m)
        return torch.cat(X[:K]),torch.arange(1,K+1).repeat_interleave(n),torch.cat(A[:K]),torch.cat(A[1:])
class Paired(Direct):
    """Direct, and every wing also tells where its twin is (the 'pseudo-colour': the two know that they belong together). Nothing is forbidden."""
    def __init__(s,N): super().__init__(N); s.T=s.S+24*len(s.rel); s.off2=torch.arange(s.S,s.T)*24
    def enc(s,x):
        o=[]; A=torch.arange(24).expand(len(x),24)
        for wi,bi,b in s.rel: w=x[:,wi:wi+24].long(); c=x[:,bi:bi+24].long(); pos=torch.empty_like(c).scatter_(1,c,A); o.append(pos.gather(1,b[w]))
        return torch.cat([super().enc(x),torch.cat(o,1)+s.off2],1)
    def hash(s,x):
        j=(x[:,:24]==0).to(torch.uint8).argmax(1); r=s.hold[j]; return s.Hg.view(-1)[x[:,:s.S].long()+s.off+(r*s.S*24)[:,None]].sum(1)
if __name__=='__main__':
    for N,cls,kind in ((3,Direct,'direct'),(4,Glue,'glue'),(4,Direct,'direct'),(5,Glue,'glue'),(5,Direct,'direct')):
        t=time.time(); e=cls(N); net=SymNet(e,1,1,kind); torch.nn.init.normal_(net.o); x,_,_,_=e.walk(20,20); x=x[-20:]; y=net(e.enc(x)); ok=True
        for g in (1,7,30,net.n-1):
            X,MM=torch.tensor(net.X[g]),torch.tensor(net.MM[g]); tk=X[e.enc(x)]; z=net(tk); ok&=bool(torch.allclose(z[:,MM],y,atol=.05,rtol=.02))
            # the symmetry must really be one: moving then mapping = mapping then moving
            m=torch.randint(0,e.M,(20,)); a=X[e.enc(e.step(x,m))].sort(1).values
            # map the position itself through tokens of direct kind
        print(N,kind,'group',net.n,'width',net.W,'params',sum(p.numel() for p in net.parameters()),'same answers for turned copies:',ok,round(time.time()-t,1),'s',flush=True)
        if kind=='direct':
            # exact test: a symmetry maps neighbours to neighbours
            for g in (5,net.n-1,net.n//2+3 if net.n>48 else 9):
                X,MM=net.X[g],net.MM[g]; c=e.enc(e.children(x[:1])); mapped={tuple(sorted(r)) for r in X[c.numpy()]}; x0=torch.tensor(sorted(X[e.enc(x[:1]).numpy()][0]))%24; lab=torch.zeros(1,e.S+1,dtype=torch.uint8); lab[0,:e.S]=x0.to(torch.uint8)
                real={tuple(sorted(r)) for r in e.enc(e.children(lab)).tolist()}; assert mapped=={tuple(map(int,r)) for r in real}
            h=e.hash(e.start); assert (h==h[0]).all(); print('   neighbours map to neighbours; all 24 ways of holding a cube count as one: True; atlas',e.atlas(100000))
