"""Collects the public 4x4 solutions (github.com/zoli801/cayley444-46296-solution, MIT) and rewrites them in our moves.
How the two move alphabets match is not assumed: it is found by testing that two different public solutions of the same cube also agree in our engine.
python corpus.py FOLDER -> out/corpus4.npz"""
import csv,json,glob,collections
from symnet import *
csv.field_size_limit(10**9)
D=sys.argv[1]; info=json.load(open(D+'/data/puzzle_info.json')); G={k:np.array(v) for k,v in info['generators'].items()}; sol=np.array(info['central_state']); st={r['initial_state_id']:np.array(list(map(int,r['initial_state'].split(',')))) for r in csv.DictReader(open(D+'/data/test.csv'))}
W=collections.defaultdict(set); bad=0
for f in glob.glob(D+'/**/*.csv',recursive=True):
    with open(f) as h:
        rd=csv.DictReader(h); c=rd.fieldnames or []; pk=next((k for k in c if k in('path','candidate_path','solution')),None); ik=next((k for k in c if k in('initial_state_id','id','ID')),None)
        if not pk or not ik: continue
        for r in rd:
            p=tuple((r[pk] or '').split('.'))
            if r[ik] not in st or p in W[r[ik]] or not all(m in G for m in p): continue
            x=st[r[ik]]
            for m in p: x=x[G[m]]
            if (x==sol).all(): W[r[ik]].add(p)
            else: bad+=1
n=[len(v) for v in W.values()]; print('cubes',len(W),'different valid solutions',sum(n),'rejected',bad,'average of the best',np.mean([min(map(len,v)) for v in W.values()]))
env=Direct(4); S0=env.start[0]; h0=env.hash(S0[None])[0]
def match(ax,flip,sg):
    """f,r,d -> our axis, layer order, direction"""
    o={}
    for i,c in enumerate('frd'):
        for l in range(4):
            h=env.k-2*(l if not flip[i] else 3-l)
            for d in (0,1): o[('-' if d else '')+c+str(l)]=env.mi[(ax[i],h,d^sg[i])]
    return o
pairs=[]
for v in W.values():
    v=sorted(v)
    if len(v)>1: pairs.append((v[0],v[1]))
pairs=pairs[:40]; ok=[]
def colour(x):                                               # what the eye sees: pieces that look alike count as the same
    return env.hash(x)
for ax in itertools.permutations(range(3)):
    for flip in itertools.product((0,1),repeat=3):
        for sg in itertools.product((0,1),repeat=3):
            m=match(ax,flip,sg); good=True
            for a,b in pairs:
                x=S0[None].clone(); y=x.clone()
                for q in reversed(a): x=env.step(x,env.inv[torch.tensor([m[q]])])
                for q in reversed(b): y=env.step(y,env.inv[torch.tensor([m[q]])])
                if colour(x)[0]!=colour(y)[0]: good=False; break
            if good: ok.append((ax,flip,sg))
print('matching alphabets',len(ok),ok[:4]); m=match(*ok[0]); ids=[];P=[]
for k,v in W.items():
    for p in v: ids.append(int(k)); P.append([m[q] for q in p])
keep=[i for i,p in enumerate(P) if len(p)<=60]; ids=[ids[i] for i in keep]; P=[P[i] for i in keep]; L=max(map(len,P)); A=np.full((len(P),L),255,np.uint8)
for i,p in enumerate(P): A[i,:len(p)]=p
np.savez_compressed('out/corpus4.npz',cube=np.array(ids),moves=A,length=np.array([len(p) for p in P])); print('saved',A.shape,np.percentile([len(p) for p in P],[0,10,50,90,100]))
