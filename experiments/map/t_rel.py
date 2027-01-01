# 3x3: does it help to SHOW the network the blocks ("pseudo-colours": where is the piece that belongs next to this one) or the exact corner distance?
# scan: exact distances of 12 groups of 6 edges (shadows.py) as extra inputs; all: scan + rel
# python t_rel.py base|rel|corner|both|scan|all minutes width
from uni import *
kind,mins,W=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); torch.set_num_threads(int(os.environ.get('TH',4))); torch.manual_seed(int(os.environ.get('SEED',0)))
env=Env(3,outer=True); R0=env.R; H24=H48[:24]
# partner tables. corner sticker slots 0..23 and edge sticker slots 24..47 are both carried around by the same 24 rotations
pts=env.pts; idx={tuple(q):i for i,q in enumerate(pts)}; R24=np.array([[idx[tuple(h@p)] for p in pts] for h in H24])
c0=0; near=[]     # the edges that touch corner sticker c0: each gives one rotation-equivariant pairing corner sticker -> edge sticker
cb=np.sign(pts[c0]); 
for e in range(24,48):
    s=np.sign(np.where(np.abs(pts[e])<.1,0,pts[e])); z=int(np.flatnonzero(s==0)[0])
    if all(s[a]==cb[a] for a in range(3) if a!=z): near.append(e)
def pairing(a0,b0):
    b=np.zeros(24,int)
    for g in range(24): b[R24[g][a0]-a0//24*24]=R24[g][b0]-24
    return torch.tensor(b)
# the sticker of an edge that lies on the same face as c0 where there is one; 6 sticker slots touch -> keep one per edge piece
byp={}
for e in near: byp.setdefault(tuple(np.sign(np.where(np.abs(pts[e])<.1,0,pts[e]))),e)
PA=[pairing(c0,e) for e in byp.values()]; PI=[torch.argsort(p) for p in PA]
def rel(x):
    """token: corner slot j -> where (relative to being joined) is the edge that belongs beside the corner sitting in j"""
    c=x[:,:24].long(); e=x[:,24:48].long(); A=torch.arange(24).expand(len(x),24); pos=torch.empty_like(e).scatter_(1,e,A); o=[]
    for p in PA[:1]: o.append(pos.gather(1,p[c]))          # all 24 corner stickers x one pairing = every corner with each of its edges
    return torch.cat(o,1)
RR=24
# exact corner distance (outer turns only; corners alone = a 2x2 seen with its whole-cube turning fixed by the still corner)
if kind in('corner','both'):
    ce=Env(3,goal=['C','F'],outer=True); n=ce.atlas(4e7) if False else None
    c2=Env(3,goal=['C'],outer=True); print('corner table',c2.atlas(5e6),c2.ar,flush=True)          # 3,674,160 corner positions = the 2x2
    def cd(x): return c2.look(c2.hash(x[:,:24]))[:,None].clamp(max=23)
if kind in('scan','all'):
    from shadows import Shadows
    SH=Shadows(env); print('shadows ready',flush=True)
EX={'base':0,'rel':RR,'corner':1,'both':RR+1,'scan':12,'all':RR+12}[kind]
base_enc=env.enc; off=torch.arange(R0+EX)*24
def enc(x):
    o=[x[:,env.ref].long()]
    if kind in('rel','both','all'): o.append(rel(x))
    if kind in('corner','both'): o.append(cd(x))
    if kind in('scan','all'): o.append(SH(x))
    return torch.cat(o,1)+off
env.enc2=enc
class E2:      # same engine, richer view for the network; positions are still told apart by the plain view
    def __getattr__(s,k): return getattr(env,k)
    def enc(s,x): return enc(x)
    def hash(s,x): return env.hash(x)
v=E2(); g=env.sol[None]; print(kind,'joined tokens on a solved cube equal the slot pairing:',bool((rel(g)==PA[0]).all()))
net=Net(R0+EX,env.M,W); avg,n,l,_=train(v,net,'Q',mins,int(os.environ.get('K',26)),log=mins*6); print(f'{kind} steps={n} loss={l:.3f}',flush=True); os.makedirs('out',exist_ok=True); torch.save(avg.state_dict(),f'out/rel_{kind}.pt')
X,o=scrambles(env,int(os.environ.get('NC',100)),'3x3-optimal'); env.atlas(2000000)
for w in eval(os.environ.get('WS','(2048,16384)')): print(kind,evaluate(v,avg,'Q',X,o,w,45),flush=True)
