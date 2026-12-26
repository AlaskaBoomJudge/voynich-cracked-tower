"""Short view trained from the start, against shutters put on the finished model, against full view."""
import sys; sys.path.insert(0,"mind"); from lib import *; import torch.nn.functional as F
from collections import defaultdict
def shut(g,m,x,view):   # same rating as gpt2.rate, but the finished model gets shutters
    NL=torch.tensor([v in("\n","=") or v[0]=="<" for v in g.V],device=g.DEV); SP=NL|torch.tensor([v==" " for v in g.V],device=g.DEV); n=len(x)-1; r=np.zeros(n); a=0
    while a<n:
        b=min(n,a+(384 if a==0 else 128)); st=max(0,b-384); q=torch.tensor(x[st:b],device=g.DEV)[None]; T=q.shape[1]; I=torch.arange(T,device=g.DEV)
        sc=(I[None]==I[:,None])[None] if view=="itself" else I[None,None]>=torch.cummax(torch.where((SP if view=="word" else NL)[q],I[None],0),1)[0][:,:,None]
        with torch.no_grad(): lp=F.log_softmax(run(g,m,q,scope=sc)[0][0].float(),-1).cpu()
        t=torch.tensor(x[st+1:b+1]); z=-lp[torch.arange(len(t)),t].numpy()/math.log(2); r[a:b]=z[a-st:]; a=b
    return r[1:]
up={"C":"ch","S":"sh","T":"cth","K":"ckh","P":"cph","F":"cfh"," ":"space","\n":"line end","=":"par. end"}
rng=np.random.default_rng(1); G=defaultdict(lambda:defaultdict(list)); tot=defaultdict(dict)
for k in (0,3,5):
    g,m=load("zl",f"f{k}_s1"); fd=g.folds(); P=[(n,g.seq(n,s,False)) for n,s,_ in g.P if fd[n]==k]; R={}
    for s in (1,2,3,6,8): 
        f=f"tinyai/gpu/f{k}_s{s}.npz"
        if os.path.exists(f): z=np.load(f); R[f"full s{s}"]=[z[n] for n,_ in P]
    for v in("itself","word","line"):
        R["shut "+v]=[shut(g,m,x,v) for _,x in P]
        for q in("","_kind"):
            f=f"mind/attack/m/zl_{v}{q}_f{k}_s1.npz"
            if os.path.exists(f): z=np.load(f); R["trained "+v+q]=[z[n] for n,_ in P]
    f=f"mind/attack/m/zl_all_kind_f{k}_s1.npz"
    if os.path.exists(f): z=np.load(f); R["full_kind"]=[z[n] for n,_ in P]
    c=np.concatenate([x[2:] for _,x in P]); print("group",k,{a:round(float(np.concatenate(b).mean()),3) for a,b in R.items()})
    if "trained line" in R:
        for a in R: G[a][k]=(R[a],[x[2:] for _,x in P],g.V)
K=[k for k in(0,3,5) if k in G["trained line"]]; print("\nearlier lines' worth per sign, groups",K,"(sign: uses, by shutters, by a model trained on lines only [95% over pages])")
full=G["full s1"]; V=full[K[0]][2]
def per(name,c): return [(np.where(x==c,l-f,0).sum(),(x==c).sum()) for k in K for l,f,x in zip(G[name][k][0],full[k][0],full[k][1])]
o=[]
for c in range(len(V)):
    b=np.array(per("trained line",c)); s=np.array(per("shut line",c)); n=b[:,1].sum()
    if n<60: continue
    q=[(lambda z:z[:,0].sum()/max(1,z[:,1].sum()))(b[rng.integers(0,len(b),len(b))]) for _ in range(1000)]; o.append((b[:,0].sum()/n,up.get(V[c],V[c]),n,s[:,0].sum()/n,*np.quantile(q,[.025,.975]),b[:,0].sum()))
T=sum(z[-1] for z in o)
for e,c,n,s,l,h,w in sorted(o,reverse=True): print(f"  {c}: {n}, shutters {s:+.2f}, fair {e:+.2f} [{l:+.2f}, {h:+.2f}], {100*w/T:.0f}% of the whole gain")
