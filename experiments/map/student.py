"""The direct network for the whole 4x4: no folding. It learns from scrambles and from short solutions, cut into every possible stretch.
A stretch i..j of a short solution, played backwards from solved, is a position that is at most j-i moves away, with its next move known.
python student.py W minutes     env: DATA walk|mix|corpus, SYM=1, PAIR=1 (wings know where their twin is),
SURE: stretches longer than this only teach 'at most this many moves' (public solutions aren't proven optimal; stretches up to 9 moves are, see opt4.py), K, CORPUS file, INIT, TOTAL, NAME, TH, LR, WP, QW, NT
Cubes 900-1042 of the corpus are never trained on; they measure whether the next move of a short solution is recognised at each depth."""
from symnet import *
from ways import Frames
import copy
E_=os.environ.get; W,mins=int(sys.argv[1]),float(sys.argv[2]); K=int(E_('K',45)); WP=float(E_('WP',4)); DATA=E_('DATA','mix'); SURE=int(E_('SURE',99)); SYM=int(E_('SYM',0)); seed=int(E_('SEED',0)); torch.set_num_threads(int(E_('TH',4))); torch.manual_seed(seed)
PAIR=int(E_('PAIR',0)); env=(Paired if PAIR else Direct)(4); M=env.M; net=SymNet(env,W//len(group(env)),2,'direct',heads=2) if SYM else Net(env.T,2*M,W,2); name=E_('NAME',f'student_{W}{"s" if SYM else ""}{"p" if PAIR else ""}_{DATA}{SURE if SURE<99 else ""}'); os.makedirs('out',exist_ok=True); G=torch.nn.functional
z=np.load(E_('CORPUS','corpus4.npz')); cu,mv,ln=torch.tensor(z['cube']),torch.tensor(z['moves']).long(),torch.tensor(z['length']).long(); tr=(cu<900).nonzero()[:,0]; te=((cu>=900)&(cu<1000)).nonzero()[:,0]; fr=Frames(env); SP=torch.stack([a for a,_,_ in fr.L]); LB=torch.stack([b for _,b,_ in fr.L]); MM=torch.stack([torch.argsort(c) for _,_,c in fr.L]); S_=env.S
def view(x,a,b,k):
    """the same positions and moves seen through symmetry k (one per row)"""
    y=torch.empty_like(x); y[:,-1]=x[:,-1]; y.scatter_(1,SP[k],LB.view(-1)[(k[:,None]*S_+torch.arange(S_))*24+x[:,:-1].long()]); R=torch.arange(len(x)); return y,MM[k,a],MM[k,b]
def stretches(n,pool,g=None,keep=8):
    """n solutions, each rebuilt backwards from solved starting at a random end j; `keep` random positions of each are used. returns x, moves left, next move, previous move (or -1)"""
    s=pool[torch.randint(0,len(pool),(n,),generator=g)]; L=ln[s]; j=(torch.rand(n,generator=g)*L*.6).long(); j=L-j                     # the end of the stretch
    x=env.start[torch.randint(0,24,(n,),generator=g)]; X=[];T=[];N_=[];P_=[]; A=mv[s]; r=torch.arange(n)
    for d in range(1,61):
        i=j-d; al=i>=0; m=A[r,i.clamp(min=0)]; y=env.step(x,env.inv[m.clamp(max=M-1)]); x=torch.where(al[:,None],y,x); X.append(x); T.append(torch.where(al,d,0)); N_.append(m); P_.append(torch.where(i>0,A[r,(i-1).clamp(min=0)],-1))
    T=torch.stack(T,1); u=torch.rand(T.shape,generator=g)*(T>0); k=u.topk(keep,1).indices; f=(torch.arange(n)[:,None]*60+k).view(-1); ok=T.view(-1)[f]>0; f=f[ok]
    return torch.stack(X,1).view(-1,S_+1)[f],T.view(-1)[f],torch.stack(N_,1).view(-1)[f],torch.stack(P_,1).view(-1)[f]
avg=copy.deepcopy(net); opt=torch.optim.Adam(net.parameters(),lr=1e-3); i0=0; done=0.
if E_('INIT'): q=torch.load(E_('INIT')); net.load_state_dict(q['net']); avg.load_state_dict(q['avg']); opt.load_state_dict(q['opt']); i0,done=q['steps'],q['mins']
total=float(E_('TOTAL',done+mins)); lr0=float(E_('LR',1e-3)); env.atlas(200000); g=torch.Generator().manual_seed(5); ex,et,en,ep=stretches(1500,te,g); ex=env.enc(ex)
def exam():
    """how high the next move of a short, unseen solution ranks among the 24, by number of moves left"""
    a=copy.deepcopy(avg); 
    if SYM: a.freeze()
    with torch.inference_mode(): y=torch.cat([a(q) for q in ex.split(8192)])
    o=[]
    for nm,s in (('distance',y[:,:M]),('move',-y[:,M:])):
        r=(s<s.gather(1,en[:,None])).sum(1); o.append(nm+' '+' '.join(f'{lo}-{lo+9}:{100*(r[(et>=lo)&(et<lo+10)]==0).float().mean():.0f}%/{r[(et>=lo)&(et<lo+10)].float().mean():.1f}' for lo in (1,11,21,31,41)))
    return ' | '.join(o)
def beams(W_):
    a=copy.deepcopy(avg); 
    if SYM: a.freeze()
    out=[]; t=time.time()
    for x in env.scramble(int(E_('NT',6)),seed=99): b,_,_=reduce_beam(env,a,x[None],W_,0,70,mode='PQ',maxhits=3); out.append(b if b<99 else None)
    return f'width {W_}: {out} {time.time()-t:.0f}s'
def save(el): torch.save(dict(net=net.state_dict(),avg=avg.state_dict(),opt=opt.state_dict(),steps=i0+i,mins=done+el/60,K=K),f'out/{name}.pt')
i=0; L=[]; t0=time.time(); spent=0; marks=[mins*60*f for f in (.33,.66)]; print(name,'params',sum(p.numel() for p in net.parameters()),'solutions',len(tr),len(te),flush=True)
while (el:=time.time()-t0-spent)<mins*60:
    for q in opt.param_groups: q['lr']=2e-5+(lr0-2e-5)*(.5+.5*math.cos(math.pi*min(1,(done+el/60)/total)))
    B=[]
    if DATA!='corpus': x,t,la,nx=env.walk(520 if DATA=='walk' else 260,K); B.append((x,t,env.inv[la],nx,torch.zeros(len(t),dtype=torch.bool)))
    if DATA!='walk':
        x,t,a,b=stretches(23400//(1 if DATA=='corpus' else 2)//8,tr); k=torch.randint(0,len(SP),(len(x),)); nb=torch.where(b>=0,env.inv[b.clamp(min=0)],0); x2,a2,b2=view(x,a,nb,k); B.append((x2,t,a2,torch.where(b>=0,b2,-1),t>SURE))
    x,t,bk,nx,am=[torch.cat(q) for q in zip(*B)]; x=env.enc(x); tf=t.float()
    for j in torch.randperm(len(x)).split(2600):
        y=net(x[j]); q=y[:,:M]+K/2; hv=nx[j]>=0; e1=q.gather(1,bk[j][:,None])[:,0]-tf[j]+1; e2=q.gather(1,nx[j].clamp(min=0)[:,None])[:,0]-tf[j]-1; e1=torch.where(am[j],e1.clamp(min=0),e1); e2=torch.where(am[j],e2.clamp(min=0),e2); l1=(e1**2).mean()/2+((e2**2)*hv).mean()/2; l2=G.cross_entropy(y[:,M:],bk[j]); l=l1+WP*l2
        opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(),50.); opt.step(); i+=1; L.append((l1.item(),l2.item()))
        with torch.no_grad(): torch._foreach_lerp_(list(avg.parameters()),list(net.parameters()),1-min(.9995,(i0+i)/(i0+i+10)))
    if marks and el>marks[0]: marks.pop(0); t=time.time(); save(el); a=np.mean(L[-2000:],0); print(f'{el:.0f}s steps={i0+i} loss={a[0]:.2f}/{a[1]:.3f}',exam(),flush=True); spent+=time.time()-t
save(el); a=np.mean(L[-2000:],0); print(f'end steps={i0+i} loss={a[0]:.2f}/{a[1]:.3f}',exam(),beams(int(E_('QW',8192))),flush=True)
