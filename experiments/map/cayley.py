"""The published CayleyPy 4x4 networks (arXiv 2502.13266, weights CC BY 4.0, zenodo 14886876) inside our own search.
python cayley.py SOLVERDIR TESTDIR agents width first count        several agents = their scores are averaged
Test cubes and best known lengths: github.com/zoli801/cayley444-46296-solution (MIT)."""
import sys,os,json,csv,time,numpy as np,torch
torch.set_num_threads(int(os.environ.get('TH',4))); F=torch.nn.functional
def load(fn):
    w=torch.load(fn,weights_only=True,map_location='cpu'); L=[]
    def lin(a,b):
        s=w[b+'.weight']/torch.sqrt(w[b+'.running_var']+1e-5); L.append((w[a+'.weight']*s[:,None],(w[a+'.bias']-w[b+'.running_mean'])*s+w[b+'.bias']))
    lin('input_layer','bn1'); lin('hidden_layer','bn2'); i=0
    while f'residual_blocks.{i}.fc1.weight' in w:
        for j in '12': lin(f'residual_blocks.{i}.fc{j}',f'residual_blocks.{i}.bn{j}')
        i+=1
    L[0]=(L[0][0].T.contiguous(),L[0][1]); return L,(w['output_layer.weight'],w['output_layer.bias'])
OFF=None
def run(net,x):
    """x: B x 96 colours"""
    L,(ow,ob)=net; h=torch.relu(F.embedding_bag(x.long()+OFF,L[0][0],mode='sum')+L[0][1])
    with torch.autocast('cpu',torch.bfloat16):
        h=torch.relu(F.linear(h,*L[1]))
        for i in range(2,len(L),2): h=torch.relu(h+F.linear(torch.relu(F.linear(h,*L[i])),*L[i+1]))
    return F.linear(h.float(),ow,ob)[:,0]
@torch.inference_mode()
def beam(nets,G,sol,x,W,maxd=70,ch=16384):
    H=torch.from_numpy(np.random.default_rng(3).integers(-2**62,2**62,(x.shape[0]*6,))); hs=lambda y:H[y.long()+OFF].sum(1); hg=hs(sol[None])[0]; s=x[None]; hp=[hs(s)]; par=[]; M=len(G)
    for d in range(maxd):
        C=[];HH=[]
        for i in range(0,len(s),8192): c=s[i:i+8192][:,G].reshape(-1,s.shape[1]); C.append(c); HH.append(hs(c))
        h=torch.cat(HH); hit=(h==hg).nonzero()
        if len(hit):
            i=int(hit[0]); p=[i%M]; i//=M
            for q in reversed(par): p.append(int(q[i])%M); i=int(q[i])//M
            return p[::-1]
        so,o=h.sort(); nw=torch.ones(len(h),dtype=torch.bool); nw[1:]=so[1:]!=so[:-1]
        for q in hp[-2:]: nw&=~torch.isin(so,q)
        ix=o[nw]; c=torch.cat(C)
        if len(ix)>W: ix=ix[sum(torch.cat([run(n,c[ix[i:i+ch]]) for i in range(0,len(ix),ch)]) for n in nets).topk(W,largest=False).indices]
        par.append(ix); s=c[ix]; hp.append(h[ix])
    return None
if __name__=='__main__':
    sd,td,ag,W,a,n=sys.argv[1],sys.argv[2],sys.argv[3].split(','),*map(int,sys.argv[4:7]); g=json.load(open(sd+'/dataset/generators.json')); G=torch.tensor(g['actions']); names=g['names']; OFF=torch.arange(G.shape[1])*6
    info=json.load(open(td+'/data/puzzle_info.json')); best={r['initial_state_id']:r['path'].split('.') for r in csv.DictReader(open(td+'/outputs/cube4_submission_46296.csv'))}; T=list(csv.DictReader(open(td+'/data/test.csv')))
    G2={k.replace('-','')+("'" if k[0]=='-' else ''):v for k,v in info['generators'].items()}; assert all((np.array(G2[k])==G[i].numpy()).all() for i,k in enumerate(names)),'different move tables'
    sol=torch.tensor(info['central_state']).to(torch.uint8); nets=[load(f'{sd}/weights/{x}.pth') for x in ag]; R=[]
    V=[float(run(nets[0],sol[None])[0])]; x=torch.tensor(list(map(int,T[a]['initial_state'].split(',')))).to(torch.uint8); print('value of solved, of a scrambled cube:',V[0],float(run(nets[0],x[None])[0]),flush=True)
    for r in T[a:a+n]:
        x=torch.tensor(list(map(int,r['initial_state'].split(',')))).to(torch.uint8); t=time.time(); p=beam(nets,G,sol,x,W)
        if p:
            y=x
            for m in p: y=y[G[m]]
            assert (y==sol).all()
        R.append((len(p) if p else None,len(best[r['initial_state_id']]))); print(r['initial_state_id'],R[-1],round(time.time()-t),'s',flush=True)
    ok=[q for q in R if q[0]]; print(f'agents {len(nets)} width {W}: solved {len(ok)}/{len(R)}, average {np.mean([q[0] for q in ok]) if ok else None}, best known on the same {np.mean([q[1] for q in ok]) if ok else None}')
