"""Side experiment, 3x3: does practising with hidden pieces make a network better at the WHOLE cube? Rules are fixed in HIDDEN-TEST.md before running.
python hidden.py arm seed steps width      arm: whole | hidden | half | fixed
All arms of one seed share the same starting weights, the same scrambles in the same order and the same number of training steps.
  whole   every lesson shows the whole cube
  hidden  half of the lessons show only a random set of pieces; the goal is then just those pieces
  half    the same lessons as `hidden`, with the hidden-piece lessons deleted (is the gain more than having fewer lessons?)
  fixed   the same dose as `hidden`, but always the same pieces hidden: the edges (does variety matter?)
Added later, because the arms above hide PLACES and not pieces (see HIDDEN-TEST.md):
  pieces  half of the lessons show only where 6 chosen edges are (48 different groups of 6) and the face centres; answers from the scramble length
  exact   the same lessons as `pieces`, answered with the exact distances of those 6 edges (shadows.py)"""
from uni import *
import copy
arm,seed,steps,W=sys.argv[1],*map(int,sys.argv[2:5]); torch.set_num_threads(int(os.environ.get('TH',4))); K=int(os.environ.get('K',26)); FAIL=40; FOCUS=os.environ.get('FOCUS')          # K, FOCUS: side question on scramble lengths, not used by the hidden-pieces test
env=Env(3,outer=True); R=env.R; HID=R*24+torch.arange(R); edges=torch.tensor([f=='M' for f in env.reffam]); assert edges.sum()==12,env.reffam
def lesson_mask(B,g):
    """which lessons hide pieces, and which pieces each of them hides"""
    on=torch.rand(B,generator=g)<.5; vis=torch.randint(1,R,(B,1),generator=g); h=torch.rand(B,R,generator=g).argsort(1)>=vis
    return on,(edges.expand(B,R) if arm=='fixed' else h)
def loss(net,x,t,bk,nx,a=None,b=None):
    y=net(x); return (((y.gather(1,bk[:,None])[:,0]+K/2-(t-1 if a is None else a))**2)+((y.gather(1,nx[:,None])[:,0]+K/2-(t+1 if b is None else b))**2)).mean()/2
if arm in ('pieces','exact'):
    from shadows import Shadows
    SH=Shadows(env,views=48)
    def show(x,v):
        """tokens that show only the 6 edges of group v and the centres"""
        c=x[:,env.ref].long(); ed=edges.expand(c.shape); keep=(SH.inn[v].gather(1,(c-0).clamp(max=23))&ed)|torch.tensor([f=='F' for f in env.reffam]); return torch.where(keep,c+env.off,HID)
torch.manual_seed(seed); net=Net(R+(R+23)//24,env.M,W); avg=copy.deepcopy(net); opt=torch.optim.Adam(net.parameters(),lr=1e-3)
torch.manual_seed(10**6+seed); gm=torch.Generator().manual_seed(2*10**6+seed)          # scrambles and masks come from separate streams
g=torch.Generator().manual_seed(77); st=torch.get_rng_state(); torch.manual_seed(77); vx,vt,vl,vn=env.walk(2000,K); torch.set_rng_state(st); vt=vt.float(); ve=env.enc(vx); a_,arm=arm,'hidden'; _,vh=lesson_mask(len(ve),g); arm=a_; vm=torch.where(vh,HID,ve)
test,_=scrambles(env,int(os.environ.get('NC',200)),length=200,seed=4242); known,opt_=scrambles(env,int(os.environ.get('NK',100)),'3x3-optimal')
def score(W2,cubes,best=None):
    L=[]
    for x in cubes:
        b,_=beam(env,avg,'Q',x,W2,45); y=x
        if b:
            for m in b[1]: y=y[:,env.perm[m]]
            assert (y==env.sol).all()
        L.append(b[0] if b else FAIL)
    return L
def report(i,full):
    with torch.inference_mode(): a,b=[float(np.mean([float(loss(avg,x[j],vt[j],env.inv[vl][j],vn[j])) for j in torch.arange(len(x)).split(13000)])) for x in (ve,vm)]
    L=score(4096,test); r=dict(arm=arm+(f' K{K}' if K!=26 else '')+(f' focus{FOCUS}' if FOCUS else ''),seed=seed,W=W,steps=i,of=steps,sec=round(time.time()-t0),err_whole=round(a,4),err_hidden=round(b,4),avg4096=float(np.mean(L)),unsolved=L.count(FAIL),lengths=L)
    if full: M=score(16384,known); r|=dict(known16384=float(np.mean(M)),gap=float(np.mean(np.array(M)-np.array(opt_,float))),known=M)
    print('RESULT',json.dumps(r),flush=True)
env.atlas(1000000); t0=time.time(); i=0; marks={steps//4,steps//2}
while i<steps:
    x,t,la,nx=env.walk(1000,K); x0=x; x=env.enc(x); t=t.float(); bk=env.inv[la]; on,h=lesson_mask(len(x),gm); gv=torch.randint(0,48,(len(x),),generator=gm)
    if FOCUS: lo,hi=map(int,FOCUS.split('-')); kp=((t>=lo)&(t<=hi))|(torch.rand(len(t))<.25); x,t,bk,nx,on,h=x[kp],t[kp],bk[kp],nx[kp],on[kp],h[kp]
    for j in torch.randperm(len(x)).split(2600):
        for q in opt.param_groups: q['lr']=2e-5+(1e-3-2e-5)*(.5+.5*math.cos(math.pi*i/steps))
        xb=x[j]; a=b=None
        if arm in ('pieces','exact'):
            o=on[j]; v=gv[j]; xb=torch.where(o[:,None],show(x0[j],v),xb)
            if arm=='exact':
                f=lambda m: SH.one(x0[j].gather(1,env.perm[m]),v).float(); a=torch.where(o,f(bk[j]),t[j]-1); b=torch.where(o,f(nx[j]),t[j]+1)
        if arm in ('hidden','fixed'): xb=torch.where(h[j]&on[j][:,None],HID,xb)
        if arm=='half': k=~on[j]; j=j[k]; xb=xb[k]
        l=loss(net,xb,t[j],bk[j],nx[j],a,b); opt.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(net.parameters(),50.); opt.step(); i+=1
        with torch.no_grad(): torch._foreach_lerp_(list(avg.parameters()),list(net.parameters()),1-min(.999,i/(i+10)))
        if i in marks: report(i,False)
        if i>=steps: break
report(i,True); os.makedirs('out',exist_ok=True); torch.save(avg.state_dict(),f'out/hidden_{arm}_{seed}.pt')
