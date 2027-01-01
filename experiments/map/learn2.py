# learned map of the 2x2 in d dimensions: straight-line distance between two cubes should order them by moves between them
from c2 import *
import time
d=int(sys.argv[1]); mins=float(sys.argv[2]); W=int(os.environ.get('WID',512)); torch.set_num_threads(int(os.environ.get('TH',1))); torch.manual_seed(0)
MULt=torch.tensor(MUL).long(); A7=torch.arange(7)
def comp(a,w):  # do a, then the moves that make w
    return MULt[w.gather(1,pos[A7,a]),a]
class Net(torch.nn.Module):
    def __init__(s,o):
        super().__init__(); s.e=torch.nn.EmbeddingBag(168,W,mode='sum'); torch.nn.init.normal_(s.e.weight,0,7**-.5)
        s.b=torch.nn.ModuleList(torch.nn.Sequential(torch.nn.Linear(W,W),torch.nn.ReLU(),torch.nn.Linear(W,W)) for _ in range(2)); s.o=torch.nn.Linear(W,o)
    def forward(s,x):
        h=torch.relu(s.e(x+A7*24))
        with torch.autocast('cpu',torch.bfloat16):
            for b in s.b: h=torch.relu(h+b(h))
        return s.o(h.float())
HYP=int(os.environ.get('HYP',0)); base=d==0;
def dist_(f,g):
    if not HYP: return ((f-g)**2).sum(-1).add(1e-6).sqrt()
    u=((f-g)**2).sum(-1); a,b=(1+(f**2).sum(-1)).sqrt(),(1+(g**2).sum(-1)).sqrt(); z=((u-(a-b)**2)/2).clamp(min=0)     # z = cosh(dist)-1
    return torch.log1p(z+(z*(z+2)+1e-9).sqrt())
net=Net(max(d,1)); lb=torch.nn.Parameter(torch.tensor([0.,0.]))
if base: torch.nn.init.constant_(net.o.bias,9.)
opt=torch.optim.Adam([*net.parameters(),lb],lr=1e-3)
DL=D.long(); cnt=torch.bincount(DL); st=torch.cat([torch.zeros(1,dtype=torch.long),cnt.cumsum(0)])
pd=cnt.float()**0.35; pd[0]=0; pd/=pd.sum()
B=4096; t0=time.time(); n=0; L=[]
while (el:=time.time()-t0)<mins*60:
    for g in opt.param_groups: g['lr']=1e-3*(1-el/(mins*60))+1e-6
    k=torch.multinomial(pd,B,replacement=True); wi=st[k]+(torch.rand(B)*cnt[k]).long(); w=S[wi].long()
    if base: pr=net(w)[:,0]
    else:
        a=S[torch.randint(0,len(S),(B,))].long(); b=comp(a,w)
        f=net(torch.cat([a,b])); r=dist_(f[:B],f[B:]); pr=lb[0].exp()*r**lb[1].exp()
    l=((pr-k)**2).mean(); opt.zero_grad(); l.backward(); opt.step(); L.append(l.item()); n+=1
with torch.no_grad():
    V=torch.cat([net(S[i:i+65536].long()) for i in range(0,len(S),65536)])
    Q=3000; a=torch.randint(1,len(S),(Q,))
    def run(goal):   # goal: index per problem
        x=a.clone(); w=None; stp=torch.full((Q,),-1)
        for t in range(40):
            stp[(x==goal)&(stp<0)]=t
            nb=N[x].long(); dist=V[nb][:,:,0] if base else dist_(V[nb],V[goal][:,None])
            x=torch.where(x==goal,x,nb.gather(1,dist.argmin(1,keepdim=True))[:,0])
        return stp
    s0=run(torch.zeros(Q,dtype=torch.long)); ok=s0>=0
    print(f"hyp={HYP} d={d} steps={n} rms={np.mean(L[-300:])**.5:.3f} to-solved: solved={ok.float().mean():.3f} optimal={((s0==DL[a]).float().mean()):.3f} extra={(s0-DL[a])[ok].float().mean():.2f}",end=' ')
    if not base:
        g=torch.randint(1,len(S),(Q,)); w=S[g].long(); ga=comp(S[a].long(),w); gi=IDX[rank(ga)].long(); s1=run(gi); ok=s1>=0
        print(f"any-goal: reached={ok.float().mean():.3f} optimal={((s1==DL[g]).float().mean()):.3f}",end='')
    print(flush=True)
