# learns the way to "glued" for an N-cube: python train_glue.py N width minutes [walk length] [threads]
from glue import *
N,W,mins=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); K=int(sys.argv[4]) if len(sys.argv)>4 else 30; TH=int(sys.argv[5]) if len(sys.argv)>5 else 4
BL=int(os.environ.get('BLOCKS',2)); torch.set_num_threads(TH); torch.manual_seed(int(os.environ.get('SEED',0)))
MODE=os.environ.get('MODE','P'); env=Glue(N); net=Net(env.T,1 if MODE=='V' else env.M,W,BL); init=os.environ.get('INIT'); name=os.environ.get('NAME',f'glue{N}_{W}{MODE}'); os.makedirs('out',exist_ok=True)
if init: net.load_state_dict(torch.load(init)); print('from',init)
import copy
avg=copy.deepcopy(net); opt=torch.optim.Adam(net.parameters(),lr=1e-3); lr0=float(os.environ.get('LR','1e-3')); lr1=2e-5
n=1000 if K<=40 else 600; BS=int(os.environ.get('BS',2600)); i=0; L=[]; t0=tl=ts=time.time()
QW=int(os.environ.get('QW',1024)) if MODE=='V' else int(os.environ.get('QW',1024))*16
def quick():
    """depth test: how many of 5 scrambles can a small beam glue, and in how many moves"""
    X=env.scramble(5); out=[]; t=time.time()
    for x in X: b,h,_=reduce_beam(env,avg,x[None],QW,0,2*K+10,mode=MODE); out.append(b if b<99 else None)
    return out,round(time.time()-t)
env.atlas(1000000)
while (el:=time.time()-t0)<mins*60:
    for g in opt.param_groups: g['lr']=lr1+(lr0-lr1)*(.5+.5*math.cos(math.pi*min(1,el/mins/60)))
    x,t,la,nx=env.walk(n,K); x=env.enc(x); y=env.inv[la]; tf=t.float()
    for j in torch.randperm(len(x)).split(BS):
        o=net(x[j])
        if MODE=='P': l=torch.nn.functional.cross_entropy(o,y[j])
        elif MODE=='V': l=((o[:,0]+K/2-tf[j])**2).mean()
        else: l=(((o.gather(1,y[j][:,None])[:,0]+K/2-tf[j]+1)**2).mean()+((o.gather(1,nx[j][:,None])[:,0]+K/2-tf[j]-1)**2).mean())/2
        opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(),5.); opt.step(); i+=1; L.append(l.item())
        with torch.no_grad(): torch._foreach_lerp_(list(avg.parameters()),list(net.parameters()),1-min(.9995,i/(i+10)))
    if time.time()-tl>max(60,mins*60/25):
        tl=time.time(); print(f'{el:.0f}s step {i} loss {np.mean(L[-1000:]):.4f} beam {quick()}',flush=True); torch.save(avg.state_dict(),f'out/{name}.pt')
print(f'steps={i} loss={np.mean(L[-2000:]):.4f}',quick(),flush=True); torch.save(avg.state_dict(),f'out/{name}.pt')
