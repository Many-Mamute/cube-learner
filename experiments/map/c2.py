# exact 2x2: all 3,674,160 positions (one corner held still), 6 quarter turns. Distances by BFS.
import numpy as np, torch, itertools, os, sys
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); sys.path.insert(0,ROOT)
from cube_learner.engine import Cube, ROT, MUL
c=Cube(2); home=c.home; ref=c.ref
pcs=[i for i in range(8) if i!=ref]; k=c.k
# piece state = rotation index (24); 3 of 24 keep it out of the held corner -> 21 legal. Moves: layers not containing the held corner
mv=[(a,h,q) for (a,h,q) in c.moves if home[ref][a]!=h]
T=np.zeros((6,7,24),np.int64)
for m,(a,h,q) in enumerate(mv):
    for p,i in enumerate(pcs):
        for r in range(24): T[m,p,r]=MUL[q,r] if (ROT[r]@home[i])[a]==h else r
# slot numbering: each piece's 24 rots -> (place 0..6, twist 0..2)
pos=np.array([[next((j for j,x in enumerate(pcs) if (ROT[r]@home[i]==home[x]).all()),7) for r in range(24)] for i in pcs])
tw=np.zeros((7,24),np.int64)
for p,i in enumerate(pcs):
    for j in range(7):
        rs=[r for r in range(24) if pos[p,r]==j]
        for t,r in enumerate(rs): tw[p,r]=t
pos=torch.tensor(pos); tw=torch.tensor(tw); T=torch.tensor(T)
F=torch.tensor([720,120,24,6,2,1,1])
def rank(s):
    A=torch.arange(7); P=pos[A,s]; L=torch.zeros(len(s),dtype=torch.long)
    for i in range(7): L+=F[i]*(P[:,i+1:]<P[:,i:i+1]).sum(1)
    t=tw[A,s]; o=torch.zeros(len(s),dtype=torch.long)
    for i in range(7): o=o*3+t[:,i]
    return L*2187+o
def expand(s): return torch.stack([T[m][torch.arange(7),s] for m in range(6)],1)
fn=os.path.join(os.path.dirname(os.path.abspath(__file__)),'c2.pt')
if not os.path.exists(fn):
    seen=torch.full((5040*2187,),-1,dtype=torch.long); s=torch.zeros(1,7,dtype=torch.long); S=[s]; seen[rank(s)]=0; n=1; d=0; D=[torch.zeros(1,dtype=torch.long)]
    while len(s):
        ch=expand(s).reshape(-1,7); r=rank(ch); ok=seen[r]<0; ch,r=ch[ok],r[ok]
        seen[r]=torch.arange(len(r)); w=seen[r]==torch.arange(len(r)); ch,r=ch[w],r[w]
        seen[r]=torch.arange(n,n+len(r)); n+=len(r); d+=1; s=ch
        if len(s): S.append(s); D.append(torch.full((len(s),),d))
    S=torch.cat(S); D=torch.cat(D); print(len(S),torch.bincount(D).tolist())
    N=torch.empty(len(S),6,dtype=torch.int32)
    for i in range(0,len(S),200000): N[i:i+200000]=seen[rank(expand(S[i:i+200000]).reshape(-1,7))].view(-1,6).int()
    torch.save(dict(S=S.to(torch.uint8),D=D.to(torch.uint8),N=N,idx=seen.int()),fn)
z=torch.load(fn); S,D,N,IDX=z['S'],z['D'],z['N'],z['idx']
def greedy(v,starts,maxm=40):
    """follow the neighbour with the lowest v; v = one number per position. returns share solved, mean extra moves, share solved with zero extra"""
    nxt=N.gather(1,v[N.long().view(-1)].view(-1,6).argmin(1,keepdim=True))[:,0].long()
    x=starts.clone(); st=torch.full((len(x),),-1)
    for t in range(maxm):
        st[(x==0)&(st<0)]=t; x=torch.where(x==0,x,nxt[x])
    ok=st>=0; ex=(st-D[starts].long())[ok]
    good=(D[nxt].long()==D.long()-1)[1:].float().mean().item()
    return dict(solved=ok.float().mean().item(),extra=ex.float().mean().item() if ok.any() else None,optimal=((ex==0).sum()/len(x)).item(),right_step=good)
