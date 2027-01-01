# symmetric network. python train_sym.py glue|direct N C minutes walklength   (width = C x number of symmetries). env: BLOCKS SEED INIT NAME LR PARTS QW NT PLAIN(width)
from symnet import *
import copy
kind,N,C,mins,K=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]); E_=os.environ.get; BL=int(E_('BLOCKS','2'))
torch.set_num_threads(int(E_('TH','4'))); torch.manual_seed(int(E_('SEED','0')))
env=Glue(N) if kind=='glue' else Direct(N); plain=int(E_('PLAIN','0'))
net=Net(env.T,env.M,plain,BL) if plain else SymNet(env,C,BL,kind); name=E_('NAME',f'{kind}{N}_{"plain"+str(plain) if plain else "sym"+str(net.W)}'); os.makedirs('out',exist_ok=True)
if E_('INIT'): net.load_state_dict(torch.load(E_('INIT')))
print(name,'width',net.W,'params',sum(p.numel() for p in net.parameters()),flush=True)
avg=copy.deepcopy(net); opt=torch.optim.Adam(net.parameters(),lr=1e-3); lr0=float(E_('LR','1e-3')); parts=int(E_('PARTS','5')); QW=int(E_('QW','4096')); NT=int(E_('NT','4')); env.atlas(300000 if kind=='glue' else 200000)
def test(W):
    a=copy.deepcopy(avg); 
    if not plain: a.freeze()
    out=[]; t=time.time()
    for x in env.scramble(NT,seed=99): b,_,_=reduce_beam(env,a,x[None],W,0,K+12,mode='Q',maxhits=10); out.append(b if b<99 else None)
    return f'beam {W}: {out} {time.time()-t:.0f}s'
n=max(200,26000//K); bs=int(E_('BS','2600')); i=0; L=[]; t0=time.time(); tp=mins*60/parts; nxt=tp; spent=0
while (el:=time.time()-t0-spent)<mins*60:
    for g in opt.param_groups: g['lr']=2e-5+(lr0-2e-5)*(.5+.5*math.cos(math.pi*min(1,el/mins/60)))
    x,t,la,nx=env.walk(n,K); x=env.enc(x); tf=t.float(); bk=env.inv[la]
    for j in torch.randperm(len(x)).split(bs):
        y=net(x[j]); l=(((y.gather(1,bk[j][:,None])[:,0]+K/2-tf[j]+1)**2).mean()+((y.gather(1,nx[j][:,None])[:,0]+K/2-tf[j]-1)**2).mean())/2
        opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(),50.); opt.step(); i+=1; L.append(l.item())
        with torch.no_grad(): torch._foreach_lerp_(list(avg.parameters()),list(net.parameters()),1-min(.9995,i/(i+10)))
    if el>nxt and el<mins*60-20: nxt+=tp; t=time.time(); torch.save(avg.state_dict(),f'out/{name}.pt'); print(f'{el:.0f}s steps={i} loss={np.mean(L[-2000:]):.3f}',test(QW),flush=True); spent+=time.time()-t
torch.save(avg.state_dict(),f'out/{name}.pt'); print(f'end steps={i} loss={np.mean(L[-2000:]):.3f}',test(QW),test(QW*4),flush=True)
