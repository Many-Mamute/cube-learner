# 3x3, same network and time: V (score each child) vs Q and P (one pass scores all 12 children)
from uni import *
mode,mins,W=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]); torch.manual_seed(0)
env=Env(3,outer=True); print(env.fam,env.S,env.R,env.M); X,o=scrambles(env,30,'3x3-optimal')
net=Net(env.R,1 if mode=='V' else env.M,W); avg,n,l,_=train(env,net,mode,mins,26)
print(mode,'steps',n,'loss',l); torch.save(avg.state_dict(),f'heads_{mode}_{W}.pt')
for at in (1,2000000):
    print('atlas',env.atlas(at),'radius',env.ar)
    for w in ((1024,) if mode=='V' else (1024,12288)): print(evaluate(env,avg,mode,X,o,w,45),flush=True)
