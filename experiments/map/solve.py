"""Whole solve of an N-cube: fold to a 3x3 in many different ways, then one search that solves all those 3x3 cubes at once and keeps the shortest total."""
from glue import *
sys.path.insert(0,ROOT); _cwd=os.getcwd(); os.chdir(ROOT)
from cube_learner import walk3 as w3
from cube_learner.engine import ROT
os.chdir(_cwd)
class Three:
    """the 3x3 end: trained distance network + exact atlas around solved"""
    def __init__(s,npz,limit=9300000,cache='/tmp/atlas3.pt'):
        w=np.load(npz); d=w['bias'].shape[0]; s.net=w3.Net(d,2); s.net.load_state_dict({k:torch.from_numpy(w[k]) for k in w.files}); s.P=w3.P
        if os.path.exists(cache+str(limit)): s.ah,s.ad,s.ar=torch.load(cache+str(limit))
        else:
            fr=torch.zeros(1,s.P,dtype=torch.uint8); hs=[s.h(fr)]; D=[torch.zeros(1,dtype=torch.uint8)]; n=1;d=0
            while n+len(fr)*9.4<limit:
                H=[];C=[]
                for i in range(0,len(fr),200000): c=w3.expand(fr[i:i+200000].long()).to(torch.uint8); H.append(s.h(c)); C.append(c)
                c=torch.cat(C);h=torch.cat(H); u,inv=torch.unique(h,return_inverse=True); first=torch.full((len(u),),-1); first[inv]=torch.arange(len(h)); ok=torch.ones(len(u),dtype=torch.bool)
                for q in hs[-2:]: ok&=~torch.isin(u,q)
                fr=c[first[ok]]; d+=1; hs.append(u[ok]); D.append(torch.full((int(ok.sum()),),d,dtype=torch.uint8)); n+=len(fr)
            h=torch.cat(hs);D=torch.cat(D);o=h.argsort(); s.ah,s.ad,s.ar=h[o],D[o],d; torch.save((s.ah,s.ad,d),cache+str(limit))
    def h(s,x):
        o=torch.zeros(len(x),dtype=torch.long)
        for p in range(s.P): o+=w3.H[p][x[:,p].long()]
        return o
    def look(s,h):
        i=torch.searchsorted(s.ah,h).clamp(max=len(s.ah)-1); return torch.where(s.ah[i]==h,s.ad[i].long(),99)
    @torch.inference_mode()
    def val(s,x): 
        o=[]
        for i in range(0,len(x),16384):
            z=x[i:i+16384]; n=s.net; h=torch.relu(n.inp(z+w3.AT*24)+n.bias)
            with torch.autocast('cpu',torch.bfloat16):
                for b in n.blocks: h=torch.relu(h+b(h))
            o.append(n.out(h.float())[:,0])
        return torch.cat(o)
    @torch.inference_mode()
    def beam(s,starts,off,W,maxd=32,best0=999):
        """starts: 3x3 positions, off: moves already spent on each. Returns (total, start index, 3x3 moves)."""
        lo=int(off.min()); best=(best0,None,None); par=[]; fr=None; hp=[]; sc=0
        for t in range(maxd):
            new=starts[off==lo+t]; ids=(off==lo+t).nonzero()[:,0]
            if fr is None: cand=new; src=-1-ids
            else:
                c=w3.expand(fr); hh=s.h(c); so,o=hh.sort(); nw=torch.ones(len(so),dtype=torch.bool); nw[1:]=so[1:]!=so[:-1]
                for q in hp[-2:]: nw&=~torch.isin(so,q)
                ix=o[nw]; cand=torch.cat([c[ix],new]); src=torch.cat([ix,-1-ids])
            if len(cand)>W:
                v=s.val(cand); sc+=len(cand); k=v.topk(W,largest=False).indices; cand,src=cand[k],src[k]
            par.append(src); fr=cand; h=s.h(fr); hp.append(h); a=s.look(h); i=int(a.argmin())
            if a[i]<99 and lo+t+int(a[i])<best[0]:
                p=[];j=i;tt=t;q=int(src[j])
                while q>=0: p.append(q%12); tt-=1; j=q//12; q=int(par[tt][j])
                best=(lo+t+int(a[i]),-1-q,p[::-1]+s.fin(fr[i:i+1]))
            if best[0]<=lo+t+s.ar: break
        return best,sc
    def fin(s,x):
        p=[]
        while True:
            d=int(s.look(s.h(x))[0])
            if d==0: return p
            c=w3.expand(x); i=int((s.look(s.h(c))==d-1).nonzero()[0]); p.append(i); x=c[i:i+1]
class Solver:
    def __init__(s,N,net,three,env=None):
        s.e=e=env or Glue(N); s.net=net; s.t=three
        R=[next(j for j in range(24) if (ROT[j]==H48[g]).all()) for g in range(24)]
        sg=np.sign; k=e.k
        # virtual 3x3 stickers: corner stickers are themselves; middle-edge stickers from M (odd N) or from the glued wings (even N)
        def key(q): return tuple(np.sign(q).astype(int)),int(np.argmax(np.abs(q)))
        cpt=e.pts[:24]
        if e.Mf: mi=e.Mf[2]; s.b=np.arange(24); mpt=e.pts[mi:mi+24]
        else:
            mi=e.W[0][2]; q=e.pts[mi]; a=next(a for a in range(3) if abs(q[a])!=k); t=q.copy(); t[a]=0; o=next(x for x in range(3) if x!=a); t[o]+=sg(t[o])*.5
            mpt=np.array([t]*24)
            for g in range(24): mpt[e.R24[g][mi]-mi]=H48[g]@t
        s.mi=mi; s.R=R; s.w_home=[]
        # rotation taking sticker home l to sticker slot t: same for corners (24x24) and edges
        s.rc=np.zeros((24,24),int); s.rm=np.zeros((24,24),int)
        for g in range(24):
            for l in range(24):
                s.rc[l,np.flatnonzero((np.abs(cpt-H48[g]@cpt[l])<1e-6).all(1))[0]]=R[g]; s.rm[l,np.flatnonzero((np.abs(mpt-H48[g]@mpt[l])<1e-6).all(1))[0]]=R[g]
        home=w3._c.home[w3.PIECES]; s.pc=[]
        for h in home:
            sn=np.sign(h)
            if (h!=0).all(): l=int(np.flatnonzero((np.sign(cpt)==sn).all(1))[0]); s.pc.append((0,l))
            else: l=int(np.flatnonzero((np.sign(mpt)==sn).all(1))[0]); s.pc.append((mi,l))
        s.cen=e.start[:,e.cs]
        s.full0=torch.tensor(np.concatenate([np.arange(f[2],f[2]+f[3])-f[2] for f in e.fam])).to(torch.uint8)
    def to3(s,X):
        """glued N-cubes (labels) -> 3x3 positions + which way the cube is held + is the parity legal"""
        e=s.e; g=(X[:,e.cs][:,None]==s.cen[None]).all(2).long(); assert (g.sum(1)==1).all(); g=g.argmax(1)
        Y=X[:,:e.S].gather(1,torch.tensor(e.R24)[g]); A=torch.arange(24).expand(len(X),24); out=torch.zeros(len(X),w3.P,dtype=torch.long)
        pos={i:torch.zeros(len(X),24,dtype=torch.long).scatter_(1,Y[:,i:i+24].long(),A) for i in (0,s.mi)}
        for p,(i,l) in enumerate(s.pc): out[:,p]=torch.tensor(s.rc if i==0 else s.rm)[l][pos[i][:,l]]
        # parity of corners and edges must agree
        cp=torch.tensor(np.array([[int(''.join('01'[int(v>0)] for v in (ROT[r]@w3._c.home[q]).tolist()),2) for r in range(24)] for q,(i,_) in zip(w3.PIECES,s.pc) if i==0]))
        ep=np.array([[hash(tuple((ROT[r]@w3._c.home[q]).tolist())) for r in range(24)] for q,(i,_) in zip(w3.PIECES,s.pc) if i!=0]); _,ep=np.unique(ep,return_inverse=True); ep=torch.tensor(ep.reshape(12,24))
        ci=[p for p,(i,_) in enumerate(s.pc) if i==0]; ei=[p for p,(i,_) in enumerate(s.pc) if i!=0]
        def sign(z): 
            o=torch.zeros(len(z),dtype=torch.long)
            for i in range(z.shape[1]): o+=(z[:,i+1:]<z[:,i:i+1]).sum(1)
            return o%2
        ok=sign(cp[torch.arange(8),out[:,ci]])==sign(ep[torch.arange(12),out[:,ei]]); 
        hc=sign(cp[torch.arange(8),torch.zeros(1,8,dtype=torch.long)]); he=sign(ep[torch.arange(12),torch.zeros(1,12,dtype=torch.long)])
        return out,g,ok if int(hc)==int(he) else ~ok
    def back(s,g,path):
        """3x3 moves (seen with the centres in place) -> moves of the N-cube as it is actually held"""
        out=[]
        for m in path:
            a,h,q=w3._c.moves[w3.MOVES[m]]; d=w3.MOVES[m]%2; n=H48[g]@I3[a]; a2=int(np.abs(n).argmax()); sg=n[a2]
            out.append(s.e.mi[(a2,int(np.sign(h)*sg)*s.e.k,d^int(sg<0))])
        return out
    def solve(s,x,W1=4096,W3=4096,slack=1,hits=400,top=20000,net=None):
        e=s.e; t=time.time(); best,hs,sc=reduce_beam(e,net or s.net,x[None],W1,slack,90,maxhits=hits)
        if not hs: return None
        P=[]; 
        for L,p in hs: P+=[q for q in finish_all(e,x[None],p,L)]
        uniq={}; 
        for p in P:
            q=x
            for m in p: q=e.step(q[None],torch.tensor([m]))[0]
            uniq.setdefault(q.numpy().tobytes(),(q,p))
        X=torch.stack([q for q,_ in uniq.values()]); paths=[p for _,p in uniq.values()]; Y,g,ok=s.to3(X); I=ok.nonzero()[:,0]; n=len(I)
        if not n: return None
        off=torch.tensor([len(p) for p in paths]); t1=time.time()-t
        b,sc3=s.t.beam(Y[I],off[I],W3)
        if b[1] is None: return None
        i=int(I[b[1]]); full=paths[i]+s.back(int(g[i]),b[2]); return dict(total=b[0],fold=len(paths[i]),fold_best=best,ways=n,moves=full,sec=(round(t1,1),round(time.time()-t-t1,1)))
    def check(s,x,moves):
        """replay on the complete cube: every face one colour, and all pieces as on a solved cube turned as a whole"""
        y=x[:s.e.S]
        for m in moves: y=y[s.e.perm[m]]
        return any((y==s.e.start[g][:s.e.S]).all() for g in range(24))
if __name__=='__main__':
    N,f=int(sys.argv[1]),sys.argv[2]; W1=int(sys.argv[3]); W3=int(sys.argv[4]); n=int(sys.argv[5]); sl=int(sys.argv[6]) if len(sys.argv)>6 else 1; hits=int(sys.argv[7]) if len(sys.argv)>7 else 400
    torch.set_num_threads(int(os.environ.get('TH',4))); e=Glue(N); w=torch.load(f); net=Net(e.T,e.M,w['b'].shape[0],len(w['l.0.weight'])and sum(k.endswith('weight') and k.startswith('l.') for k in w)//2); net.load_state_dict(w)
    t3=Three('nets/optimal3.npz'); S=Solver(N,net,t3); S.e.atlas(int(os.environ.get('ATLAS',60000))); print('3x3 atlas radius',t3.ar,'fold atlas radius',S.e.ar,flush=True)
    tot=[]
    for i,x in enumerate(S.e.scramble(n,seed=int(os.environ.get('SCR',5)))):
        r=S.solve(x,W1,W3,sl,hits)
        if r: assert S.check(x,r['moves']) and len(r['moves'])==r['total']; tot.append(r['total']); print(i,{k:v for k,v in r.items() if k!='moves'},flush=True)
        else: print(i,'not solved',flush=True)
    print(f'N={N} solved {len(tot)}/{n} average {np.mean(tot) if tot else None} quarter turns of single layers')
