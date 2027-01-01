"""A network that looks at pieces and how they relate (attention) instead of one big sum. One token per place on the cube; each token knows which
piece sits there and, for edge halves, where its partner is ("pseudo-colour"). Same interface as the other networks: x = token ids of env.enc."""
from symnet import *
class Attn(torch.nn.Module):
    def __init__(s,env,D=128,layers=3,heads=4,ff=4,out=1):
        super().__init__(); s.T=env.T; s.D=D; s.h=heads; s.M=env.M; P=torch.nn.Parameter; L=torch.nn.Linear
        s.e=P(torch.randn(env.T*24,D)*.1); s.cls=P(torch.randn(1,1,D)*.1); s.n1=torch.nn.ModuleList(torch.nn.LayerNorm(D) for _ in range(layers)); s.n2=torch.nn.ModuleList(torch.nn.LayerNorm(D) for _ in range(layers))
        s.qkv=torch.nn.ModuleList(L(D,3*D) for _ in range(layers)); s.pr=torch.nn.ModuleList(L(D,D) for _ in range(layers)); s.f1=torch.nn.ModuleList(L(D,ff*D) for _ in range(layers)); s.f2=torch.nn.ModuleList(L(ff*D,D) for _ in range(layers)); s.nf=torch.nn.LayerNorm(D); s.o=L(D,env.M*out); torch.nn.init.zeros_(s.o.weight); torch.nn.init.zeros_(s.o.bias)
    def forward(s,x):
        F=torch.nn.functional; B=len(x); h=torch.cat([s.cls.expand(B,1,s.D),F.embedding(x,s.e)],1)
        with torch.autocast('cpu',torch.bfloat16):
            for i in range(len(s.qkv)):
                z=s.n1[i](h); q,k,v=s.qkv[i](z).view(B,-1,3,s.h,s.D//s.h).permute(2,0,3,1,4); last=i==len(s.qkv)-1
                if last: q=q[:,:,:1]; h=h[:,:1]                                  # only the summary token is read at the end
                a=F.scaled_dot_product_attention(q,k,v).transpose(1,2).reshape(B,-1,s.D); h=h+s.pr[i](a); h=h+s.f2[i](F.gelu(s.f1[i](s.n2[i](h))))
            y=s.o(s.nf(h[:,0]))
        return y.float()
if __name__=='__main__':
    torch.set_num_threads(4); e=Glue(4); x,t,_,_=e.walk(1000,26); x=e.enc(x)
    for nm,net in (('sum 512',Net(e.T,48,512,2)),('sum 1024',Net(e.T,48,1024,2)),('attention 96x2',Attn(e,96,2,out=2)),('attention 128x3',Attn(e,128,3,out=2))):
        opt=torch.optim.Adam(net.parameters()); 
        for r in range(4):
            if r==1: t=time.time()
            l=net(x[r*2600:r*2600+2600]).square().mean(); opt.zero_grad(); l.backward(); opt.step()
        a=(time.time()-t)/3; t=time.time()
        with torch.inference_mode(): net(x[:8192])
        print(nm,'params',sum(p.numel() for p in net.parameters()),f'{a*1000:.0f} ms per training step, {8192/(time.time()-t):.0f} positions per second',flush=True)
