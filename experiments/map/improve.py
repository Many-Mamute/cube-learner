"""The student improves the teacher: take a finished 4x4 solution, go back to L moves before its end, and let the direct network (whole 4x4, nothing folded)
look for a shorter way home from there. Every shorter way is replayed on the whole cube before it counts.
python improve.py net width "L1,L2,.." source first n       source: pub = best public solution of cubes first.. ; or a json file {cube: moves} written by ways.py"""
from symnet import *
E_=os.environ.get
def load_direct(f):
    q=torch.load(f); w=q['avg']; T=w['e'].shape
    if T[0]<T[1]:        # symmetric
        pair=T[1]//24>72; env=(Paired if pair else Direct)(4); net=SymNet(env,T[0],sum(k.startswith('k.') for k in w)//2,'direct',heads=w['o'].shape[1]//env.M); net.load_state_dict(w); net.freeze(); return env,net
    env=(Paired if T[0]//24>72 else Direct)(4); net=Net(env.T,2*env.M,T[1],sum(k.endswith('weight') and k.startswith('l.') for k in w)//2); net.load_state_dict(w); return env,net
def rebuild(env,mv):
    x=env.start[:1]
    for m in reversed(mv): x=env.step(x,env.inv[torch.tensor([int(m)])])
    return x
def best_public(c):
    z=np.load('corpus4.npz'); k=np.flatnonzero(z['cube']==c); k=k[z['length'][k].argmin()]; return z['moves'][k][:z['length'][k]].tolist()
def solved(env,x): return bool((env.hash(x)==env.hash(env.start[:1])).all())
@torch.inference_mode()
def improve(env,net,x,mv,W,Ls,log=None):
    """x: the cube. mv: a solution. Returns a solution that is never longer."""
    i=0
    while i<len(Ls):
        L=min(Ls[i],len(mv)); y=x
        for m in mv[:-L]: y=env.step(y,torch.tensor([m]))
        b,hits,sc=reduce_beam(env,net,y,W,0,L-1,mode='PQ',maxhits=3); got=b<L and bool(hits)
        if got:
            p=next(iter(finish_all(env,y,hits[0][1],b))); new=mv[:-L]+p; z=x
            for m in new: z=env.step(z,torch.tensor([m]))
            assert solved(env,z) and len(new)<len(mv)
            if log is not None: log.append((L,b))
            mv=new; i=0
        else: i+=1
    return mv
if __name__=='__main__':
    f,W,Ls,src,c0,n=sys.argv[1],int(sys.argv[2]),[int(a) for a in sys.argv[3].split(',')],sys.argv[4],int(sys.argv[5]),int(sys.argv[6]); torch.set_num_threads(int(E_('TH',4))); torch.manual_seed(0); env,net=load_direct(f); env.atlas(int(E_('ATLAS',1000000))); print('exact zone',env.ar,flush=True)
    S={c:best_public(c) for c in range(c0,c0+n)} if src=='pub' else {int(k):v for k,v in json.load(open(src)).items()}; out={}; a=[];b=[]
    for c,mv in S.items():
        t=time.time(); x=rebuild(env,mv) if src=='pub' else rebuild(env,best_public(c)); lg=[]; new=improve(env,net,x,mv,W,Ls,lg); out[c]=new; a.append(len(mv)); b.append(len(new)); print(c,len(mv),'->',len(new),lg,f'{time.time()-t:.0f}s',' '.join(map(str,new)) if len(new)<len(mv) else '',flush=True)
    print(f'{src} W={W} L={Ls}: {len(a)} solutions, average {np.mean(a):.2f} -> {np.mean(b):.2f}, shorter in {sum(q<p for p,q in zip(a,b))}',flush=True); os.makedirs('out',exist_ok=True); json.dump(out,open(f'out/improved_{os.path.basename(src)}_{c0}.json','w'))
