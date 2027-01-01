# A map where every move is an EXACT fixed rotation of space: coordinates = "these k pieces sit in exactly these places". How good is straight-line distance for each k?
from c2 import *
import time
torch.set_num_threads(4); torch.manual_seed(0)
starts=torch.randint(1,len(S),(20000,))
cnt=torch.bincount(D.long()).float()
d=D.float(); wt=(1/cnt[D.long()])**float(os.environ.get('PW','0.5')); wt/=wt.mean()
s=S.long()
for k in range(1,6):
    t=time.time(); subs=list(itertools.combinations(range(7),k)); cols=[]; off=0
    for sub in subs:
        code=torch.zeros(len(s),dtype=torch.long)
        for p in sub: code=code*24+s[:,p]
        u,inv=code.unique(return_inverse=True); cols.append((inv+off).int()); off+=len(u)
    def A(w): 
        o=torch.zeros(len(s))
        for c_ in cols: o+=w[c_]
        return o
    def At(r):
        o=torch.zeros(off)
        for c_ in cols: o.index_add_(0,c_,r)
        return o
    sw=wt
    # conjugate gradient on weighted least squares, tiny ridge
    x=torch.zeros(off); m=(d*sw).sum()/sw.sum(); b=At(sw*(d-m)); r=b.clone(); diag=At(sw)+1e-2; z_=r/diag; p=z_.clone(); rz=(r*z_).sum()
    for it in range(150 if k<5 else 60):
        Ap=At(sw*A(p))+1e-2*p; al=rz/(p*Ap).sum(); x+=al*p; r-=al*Ap; z_=r/diag; rz2=(r*z_).sum(); p=z_+rz2/rz*p; rz=rz2
    v=A(x)+m; 
    print(k,'dims',off,'rms',((v-d)**2).mean().sqrt().item(),greedy(v,starts),round(time.time()-t),flush=True)
