"""Where are fold networks good or bad? Errors by number of moves from folded: how far (level) and which way (direction). python depth.py net net ..."""
from ways import *
if __name__=='__main__':
    torch.set_num_threads(4); torch.manual_seed(5); K=26; R=[]; fs=sys.argv[1:]
    with torch.inference_mode():
        for f in fs:
            net=load(4,f,'PQ'); e=net.env[0]
            if not R: x,t,la,nx=e.walk(4000,K); bk=e.inv[la]; r=torch.arange(len(x))
            o=torch.cat([net(e.enc(q)) for q in x.split(8192)]); q=o[:,:24]+K/2; e1=q[r,bk]-t+1; e2=q[r,nx]-t-1
            R.append([((e1+e2)/2)**2,((e1-e2)/2)**2,torch.nn.functional.cross_entropy(o[:,24:],bk,reduction='none'),100*(o[:,24:].argmax(1)==bk).float(),100*(q.argmin(1)==bk).float()])
    print(fs)
    for i,n in enumerate(('how far, squared error','which way, squared error','error of the move answer','last move found by the move answer, %','last move found by the distance answer, %')):
        print(n)
        for a,b in ((1,3),(4,6),(7,9),(10,12),(13,16),(17,20),(21,26)): k=(t>=a)&(t<=b); print(f'  {a:2}-{b:2}',' '.join(f'{z[i][k].mean().item():7.3f}' for z in R),flush=True)
