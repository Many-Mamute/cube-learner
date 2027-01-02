"""SCAN for the fold of the 4x4: exact distances of small parts of the job, out of tables, as extra inputs.
  wings    how many moves until 3 chosen pairs of twins sit together (24 turned copies of one choice)
  centres  how many moves until 2 colours each fill a face, on the right sides of each other (3 opposite and 12 neighbouring pairs of colours)
Everything else is ignored, so each number is a true lower limit of the distance to a folded cube."""
from symnet import *
import math
class GlueScan(Glue):
    def __init__(s,N=4,want=24):
        super().__init__(N); assert N==4; s.T0=s.T; G=s.G=group(s); wi,_,b=s.rel[0]; s.wi=wi; b=b.numpy(); s.tw=b; pairs=sorted({tuple(sorted((j,int(b[j])))) for j in range(24)}); own=np.zeros(24,int)
        for i,p in enumerate(pairs): own[list(p)]=i
        W=[g[0][wi:wi+24]-wi for g in G]; rg=np.random.default_rng(2)
        for _ in range(5000):
            A=sorted(rg.choice(12,3,replace=False)); sets={}
            for h in range(len(G)): sets.setdefault(frozenset(own[W[h][pairs[a][0]]] for a in A),h)
            if len(sets)==want: break
        st=np.array([x for a in A for x in pairs[a]]); names=list(sets); hs=list(sets.values()); s.nw=len(hs); s.lab=torch.tensor(np.array([W[h][st] for h in hs])).view(-1); s.iv=torch.tensor(np.array([np.argsort(W[h]) for h in hs])).view(-1); s.pw=torch.tensor([24**(5-i) for i in range(6)]); s.vo=(torch.arange(s.nw)*24)[:,None]
        s.aw=np.array([[names.index(frozenset(own[W[g][pairs[e][0]]] for e in S)) for S in names] for g in range(len(G))])
        opp=[(0,1),(2,3),(4,5)]; adj=[(p,q) for p in range(6) for q in range(p+1,6) if p//2!=q//2]; s.cp=opp+adj; s.ac=np.array([[s.cp.index(tuple(sorted((g[1][p],g[1][q])))) for p,q in s.cp] for g in G]); s.ca=torch.tensor([p for p,_ in s.cp]); s.cb=torch.tensor([q for _,q in s.cp])
        s.T=s.T0+s.nw+15; s.off2=torch.arange(s.T0,s.T)*24; s.off=torch.arange(s.T0)*24; cache=os.environ.get('SCAN4','/tmp/scan4.pt')
        # every set of 4 places out of 24 gets a number
        R=torch.full((1<<24,),-1,dtype=torch.int16); cm=np.array(list(itertools.combinations(range(24),4))); ms=(1<<cm).sum(1); s.nc=len(cm); R[torch.tensor(ms)]=torch.arange(s.nc,dtype=torch.int16); s.R=R; s.cz=int(s.cs[0]); s.bit=(1<<torch.arange(24)).int()
        if os.path.exists(cache): s.TW,s.TO,s.TA,s.aw_,s.ao_,s.aa_=torch.load(cache)
        else:
            n3=24**3; d=np.unravel_index(np.arange(n3),(24,)*3); P=[np.argsort(s.perm[m].numpy()) for m in range(s.M)]; m3=torch.tensor(np.array([(lambda t: t[d[0]]*576+t[d[1]]*24+t[d[2]])(p[wi:wi+24]-wi) for p in P]))
            q=np.array([(x,b[x],y,b[y],z,b[z]) for x in range(24) for y in range(24) for z in range(24) if len({x,b[x],y,b[y],z,b[z]})==6]); s.TW,s.aw_=s.bfs(torch.full((24**6,),255,dtype=torch.uint8),torch.tensor((q*s.pw.numpy()).sum(1)),lambda m,f: m3[m][f//n3]*n3+m3[m][f%n3])
            cz=s.cz; tr=torch.tensor(np.array([R.numpy()[(1<<(p[cz:cz+24]-cz)[cm]).sum(1)] for p in P]).astype(np.int64)); nc=s.nc; fc=s.face[cz:cz+24]; home=[int(R[int((1<<np.flatnonzero(fc==f)).sum())]) for f in range(6)]; go=lambda m,f: tr[m][f//nc]*nc+tr[m][f%nc]
            turn=[g[1] for g in G[:48]]; det=[round(np.linalg.det(h)) for h in H48]
            sv=lambda p,q_: torch.unique(torch.tensor([home[int(t[p])]*nc+home[int(t[q_])] for t,e in zip(turn,det) if e==1]))
            s.TO,s.ao_=s.bfs(torch.full((nc*nc,),255,dtype=torch.uint8),sv(0,1),go); s.TA,s.aa_=s.bfs(torch.full((nc*nc,),255,dtype=torch.uint8),sv(0,2),go)
            tmp=cache+str(os.getpid()); torch.save((s.TW,s.TO,s.TA,s.aw_,s.ao_,s.aa_),tmp); os.replace(tmp,cache)
    def bfs(s,T,fr,go):
        T[fr]=0; ar=[len(fr)]; k=0
        while True:
            k+=1; n=0
            for m in range(s.M):
                for f in fr.split(4000000): y=go(m,f); y=y[T[y]==255]; T[y]=k
            fr=(T==k).nonzero()[:,0]
            if not len(fr): return T,ar
            ar.append(len(fr))
    def scan(s,x):
        n=len(x); w=x[:,s.wi:s.wi+24].long(); pos=torch.empty_like(w).scatter_(1,w,torch.arange(24).expand(n,24)); p=pos[:,s.lab].view(n,s.nw,6); a=s.TW[(s.iv[p+s.vo]*s.pw).sum(2)]
        z=x[:,s.cz:s.cz+24]; r=torch.stack([s.R[((z==c).int()*s.bit).sum(1)] for c in range(6)],1).long(); i=r[:,s.ca]*s.nc+r[:,s.cb]; return torch.cat([a,s.TO[i[:,:3]],s.TA[i[:,3:]]],1).long()
    def enc(s,x): return torch.cat([super().enc(x),s.scan(x)+s.off2],1)
    def hash(s,x): return s.H[Glue.enc(s,x)].sum(1)
    def extra_maps(s,X):
        """how each symmetry moves the extra inputs"""
        for g,x in enumerate(X):
            for v in range(s.nw): x[(s.T0+v)*24:(s.T0+v+1)*24]=(s.T0+s.aw[g][v])*24+np.arange(24)
            t=s.T0+s.nw
            for v in range(15): x[(t+v)*24:(t+v+1)*24]=(t+s.ac[g][v])*24+np.arange(24)
if __name__=='__main__':
    t=time.time(); torch.manual_seed(0); e=GlueScan(); print('tables',round(time.time()-t),'s; wings',e.aw_,'opposite centres',e.ao_,'neighbour centres',e.aa_,flush=True)
    x,tt,la,nx=e.walk(200,24); d=e.scan(x); print('folded = 0:',bool((e.scan(e.start)==0).all()),'never above scramble:',bool((d<=tt[:,None]).all()),'mean wings/opposite/neighbour at 24:',[round(d[tt==24][:,a:b].float().mean().item(),2) for a,b in ((0,e.nw),(e.nw,e.nw+3),(e.nw+3,e.nw+15))])
    c=e.children(x[-300:]); print('a move changes it by at most 1:',bool(((e.scan(c).view(300,e.M,-1)-d[-300:,None]).abs()<=1).all()))
    net=SymNet(e,1,1,'glue'); torch.nn.init.normal_(net.o); ok=True; ok2=True; y=x[-50:]
    for g in (1,7,30,50,95):
        sp,fm,mm=e.G[g]; z=y.clone(); cz=e.cz
        for f in e.fam: i,n=f[2],f[3]; v=y[:,i:i+n].long(); z[:,torch.tensor(sp[i:i+n])]=(torch.tensor(fm)[v] if f[0]=='Z' else torch.tensor(sp[i:i+24]-i)[v]).to(torch.uint8)
        a=torch.tensor(net.X[g])[e.enc(y)].sort(1).values; ok&=bool((a==e.enc(z).sort(1).values).all()); ok2&=bool(torch.allclose(net(torch.tensor(net.X[g])[e.enc(y)])[:,torch.tensor(net.MM[g])],net(e.enc(y)),atol=.05,rtol=.02))
    print('turned cube reads as turned inputs:',ok,' same answers:',ok2); t=time.time(); e.enc(x); print('microseconds per position',1e6*(time.time()-t)/len(x))
