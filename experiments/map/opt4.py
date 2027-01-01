# python opt4.py stretch_length cubes table_depth [plant]
# how often is a stretch of a public 4x4 solution really the shortest way? exact check: no shorter way exists if walking out from both ends with L-1 moves in total never meets
import sys,time; sys.path.insert(0,'.')
from symnet import *
torch.set_num_threads(1); torch.manual_seed(0); env=Direct(4); z=np.load('corpus4.npz'); mv,ln,cu=torch.tensor(z['moves']).long(),torch.tensor(z['length']).long(),torch.tensor(z['cube'])
L=int(sys.argv[1]); n=int(sys.argv[2]); A_=int(sys.argv[3]); t0=time.time()
# every position within A_ moves of solved
fr=env.start[:1]; hs=[env.hash(fr)]; seen=hs[0]; tot=[1]
for d in range(A_):
    H=[];C=[]
    for f in fr.split(20000): c=env.children(f); h=env.hash(c); u,i=np.unique(h.numpy(),return_index=True); H.append(torch.tensor(u)); C.append(c[torch.tensor(i)])
    h=torch.cat(H); c=torch.cat(C); u,i=np.unique(h.numpy(),return_index=True); u=torch.tensor(u); k=~torch.isin(u,seen); hs.append(u[k]); fr=c[torch.tensor(i)][k] if d<A_-1 else None; seen=torch.cat([seen,u[k]]); tot.append(int(k.sum()))
h=torch.cat(hs); D=torch.cat([torch.full((len(q),),i) for i,q in enumerate(hs)]); h,o=h.sort(); D=D[o]; print('positions by distance',tot,f'{time.time()-t0:.0f}s',flush=True)
def look(q): i=torch.searchsorted(h,q).clamp(max=len(h)-1); return torch.where(h[i]==q,D[i],99)
def dist(x,cap):
    """shortest way to solved if it is below cap, else cap"""
    best=min(cap,int(look(env.hash(x[None]))[0])); f=x[None]; d=0; sn=env.hash(f)
    while d+1+A_<cap or (d+1<best and d+1+0<best and d+1+A_<cap+0):
        d+=1; c=torch.cat([env.children(g) for g in f.split(20000)]); q=env.hash(c); u,i=np.unique(q.numpy(),return_index=True); u=torch.tensor(u); k=~torch.isin(u,sn); f=c[torch.tensor(i)][k]; sn=torch.cat([sn,u[k]]); best=min(best,d+int(look(u[k]).min()))
        if best<=d+A_: break
    return best
best={}
for i in range(len(ln)):
    c=int(cu[i]); 
    if c not in best or ln[i]<ln[best[c]]: best[c]=i
ix=torch.tensor([v for c,v in best.items() if c>=43]); r=torch.randperm(len(ix))[:n]; out=[]
for i in ix[r]:
    a=int(torch.randint(0,int(ln[i])-L+1,(1,))); x=env.start[:1]
    for m in reversed(mv[i][a:a+L].tolist()): x=env.step(x,env.inv[torch.tensor([m])])
    out.append(dist(x[0],L))
out=np.array(out); print(f'stretches of {L} moves from the best public solution of {n} cubes: truly shortest {100*(out==L).mean():.0f}%, average true length {out.mean():.2f}, {time.time()-t0:.0f}s',flush=True)
if len(sys.argv)>4:     # can the check see a shortcut that we put in on purpose? a, b, a-back with a and b on the same axis is really 1 move
    bad=[]
    for i in ix[r][:10]:
        x=env.start[:1]; m0=mv[i][5:5+L-3].tolist(); p=int(torch.randint(0,env.M,(1,))); q=next(k for k in range(env.M) if env.moves[k][0]==env.moves[p][0] and env.moves[k][1]!=env.moves[p][1]); s=m0+[p,q,int(env.inv[p])]
        for m in reversed(s): x=env.step(x,env.inv[torch.tensor([m])])
        bad.append(dist(x[0],L))
    print('planted detours: true length found',bad,'instead of',L,flush=True)
