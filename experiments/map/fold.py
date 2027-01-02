"""Trains the way to "glued" with two answers from one network: how far is every next position (Q) and which move undoes the last one (P).
python fold.py N width minutes     width 96*k with SYM=1: symmetric network.   env: K walk length, FOCUS lo-hi, BLOCKS, SEED, LR, WP weight of P, LV weight of 'how far' against 'which way' inside Q (1 = plain squared error), INIT (a saved file: goes on from there),
SCAN=1 exact part distances as extra inputs (scan4.py), TOTAL planned minutes over all legs (for the learning rate), NAME, TH, NT test cubes, QW search width"""
from symnet import *
import copy
E_=os.environ.get; N,W,mins=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); K=int(E_('K',26)); BL=int(E_('BLOCKS',2)); WP=float(E_('WP',4)); F_=E_('FOCUS'); LV=float(E_('LV',1)); SYM=int(E_('SYM',0)); seed=int(E_('SEED',0))
torch.set_num_threads(int(E_('TH',4))); torch.manual_seed(seed); SC=int(E_('SCAN',0))
if SC: from scan4 import GlueScan
env=(GlueScan if SC else Glue)(N); M=env.M; net=SymNet(env,W//len(group(env)),BL,'glue',heads=2) if SYM else Net(env.T,2*M,W,BL); name=E_('NAME',f'fold{N}_{W}{"s" if SYM else ""}{"c" if SC else ""}'); os.makedirs('out',exist_ok=True)
avg=copy.deepcopy(net); opt=torch.optim.Adam(net.parameters(),lr=1e-3); i0=0; done=0.
if E_('INIT'):
    z=torch.load(E_('INIT')); net.load_state_dict(z['net']); avg.load_state_dict(z['avg']); opt.load_state_dict(z['opt']); i0,done=z['steps'],z['mins']; torch.manual_seed(seed+10**6+i0)
total=float(E_('TOTAL',done+mins)); lr0=float(E_('LR',1e-3)); n=1000; bs=2600; i=0; L=[]; t0=time.time(); spent=0; env.atlas(1000000); G=torch.nn.functional; marks=[mins*60*f for f in (.33,.66)]
print(name,'params',sum(p.numel() for p in net.parameters()),'from step',i0,flush=True)
def save(el): torch.save(dict(net=net.state_dict(),avg=avg.state_dict(),opt=opt.state_dict(),steps=i0+i,mins=done+el/60,K=K),f'out/{name}.pt')
def test(W_):
    a=copy.deepcopy(avg); 
    if SYM: a.freeze()
    out=[]; t=time.time()
    for x in env.scramble(int(E_('NT',12)),seed=99): b,_,_=reduce_beam(env,a,x[None],W_,0,K+10,mode='PQ',maxhits=10); out.append(b if b<99 else None)
    ok=[b for b in out if b]; return f'width {W_}: folded {len(ok)}/{len(out)} avg {np.mean(ok) if ok else None} {out} {time.time()-t:.0f}s'
while (el:=time.time()-t0-spent)<mins*60:
    for g in opt.param_groups: g['lr']=2e-5+(lr0-2e-5)*(.5+.5*math.cos(math.pi*min(1,(done+el/60)/total)))
    x,t,la,nx=env.walk(n,K); bk=env.inv[la]
    if F_: lo,hi=map(int,F_.split('-')); kp=((t>=lo)&(t<=hi))|(torch.rand(len(t))<.25); x,t,bk,nx=x[kp],t[kp],bk[kp],nx[kp]
    x=env.enc(x); tf=t.float()
    for j in torch.randperm(len(x)).split(bs):
        y=net(x[j]); q=y[:,:M]; e1=q.gather(1,bk[j][:,None])[:,0]+K/2-tf[j]+1; e2=q.gather(1,nx[j][:,None])[:,0]+K/2-tf[j]-1; l1=(LV*((e1+e2)/2)**2+((e1-e2)/2)**2).mean(); l2=G.cross_entropy(y[:,M:],bk[j]); l=l1+WP*l2
        opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(),50.); opt.step(); i+=1; L.append((l1.item(),l2.item()))
        with torch.no_grad(): torch._foreach_lerp_(list(avg.parameters()),list(net.parameters()),1-min(.9995,(i0+i)/(i0+i+10)))
    if marks and el>marks[0]: marks.pop(0); t=time.time(); save(el); a=np.mean(L[-2000:],0); print(f'{el:.0f}s steps={i0+i} distance loss={a[0]:.3f} move loss={a[1]:.4f}',test(int(E_('QW',8192))),flush=True); spent+=time.time()-t
save(el); a=np.mean(L[-2000:],0); print(f'end steps={i0+i} distance loss={a[0]:.3f} move loss={a[1]:.4f}',test(int(E_('QW',8192))),flush=True)
