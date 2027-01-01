# direct network for a whole N-cube: python train_direct.py N width minutes walklength [outer]   (env: BLOCKS, MODE, SEED, INIT, NAME, LR, FAMS)
from uni import *
N,W,mins,K=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]); MODE=os.environ.get('MODE','Q'); BL=int(os.environ.get('BLOCKS',2))
torch.set_num_threads(int(os.environ.get('TH',4))); torch.manual_seed(int(os.environ.get('SEED',0)))
env=Env(N,outer=len(sys.argv)>5); net=Net(env.R,1 if MODE=='V' else env.M,W,BL,norm=bool(int(os.environ.get('NORM',0)))); name=os.environ.get('NAME',f'direct{N}_{W}{MODE}'); os.makedirs('out',exist_ok=True)
if os.environ.get('INIT'): net.load_state_dict(torch.load(os.environ['INIT']))
print(N,'params',sum(p.numel() for p in net.parameters()),'tokens',env.R,'moves',env.M,flush=True)
env.atlas(300000); rng=int(os.environ.get('QW',4096)); parts=int(os.environ.get('PARTS',6)); opt=torch.optim.Adam(net.parameters(),lr=1e-3)
X,o=scrambles(env,6,{3:'3x3-optimal' if len(sys.argv)>5 else None,4:'4x4'}.get(N))
tot=0; lr0=float(os.environ.get('LR','1e-3'))
import copy
avg=copy.deepcopy(net); t0=time.time(); i=0; L=[]; tl=t0; nx_t=mins*60/parts
n=1000 if K<=40 else 500; bs=int(os.environ.get('BS',2600))
while (el:=time.time()-t0)<mins*60:
    for g in opt.param_groups: g['lr']=2e-5+(lr0-2e-5)*(.5+.5*math.cos(math.pi*min(1,el/mins/60)))
    x,t,la,nx=env.walk(n,K); x=env.enc(x); tf=t.float(); bk=env.inv[la]
    for j in torch.randperm(len(x)).split(bs):
        y=net(x[j])
        if MODE=='V': l=((y[:,0]+K/2-tf[j])**2).mean()
        else: l=(((y.gather(1,bk[j][:,None])[:,0]+K/2-tf[j]+1)**2).mean()+((y.gather(1,nx[j][:,None])[:,0]+K/2-tf[j]-1)**2).mean())/2
        opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(),50.); opt.step(); i+=1; L.append(l.item())
        with torch.no_grad(): torch._foreach_lerp_(list(avg.parameters()),list(net.parameters()),1-min(.9995,i/(i+10)))
    if el>nx_t or el+30>mins*60 and el<mins*60-30:
        nx_t+=mins*60/parts; torch.save(avg.state_dict(),f'out/{name}.pt'); print(f'{el:.0f}s steps={i} loss={np.mean(L[-2000:]):.3f}',evaluate(env,avg,MODE,X,o,rng,2*K),flush=True)
torch.save(avg.state_dict(),f'out/{name}.pt'); print(f'end steps={i} loss={np.mean(L[-2000:]):.3f}',evaluate(env,avg,MODE,X,o,4*rng,2*K),flush=True)
