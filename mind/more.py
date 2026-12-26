import sys; sys.path.insert(0,"mind"); from lib import *; import json,torch.nn.functional as F
from collections import Counter,defaultdict
R=[json.load(open(f"mind/zl_f{k}_s1.json")) for k in range(8)]
print("mean loss when knocked out (all, word end, first, inside), copies hurt >.002; look% itself/before/earlier/space/last word/line/earlier lines")
for k in R[0]["kill"]:
    a=np.array([r["kill"][k] for r in R]); l=np.mean([r["look"][int(k[1])][int(k[3])] for r in R],0) if k[0]=="h" else []
    print(k,a.mean(0).round(3),(a>.002).sum(0),(100*np.array(l)).round())
for k in ("heads0","heads1","heads2"): print(k,np.mean([r["killall"][k] for r in R],0).round(3))
print({k:np.mean([r["scope"][k] for r in R],0).round(2) for k in R[0]["scope"]},np.mean([r["base"] for r in R],0).round(2))
# what the page and the line tell: gain by sign to be guessed
G=defaultdict(lambda:[0,0.,0.]); up={"C":"ch","S":"sh","T":"cth","K":"ckh","P":"cph","F":"cfh"}; ex=None
with torch.no_grad():
    for k in range(8):
        g,m=load("zl",f"f{k}_s1"); fd=g.folds(); X,W,M=windows(g,{n for n in fd if fd[n]==k}); X=X.to(g.DEV); x,y=X[:,:-1],X[:,1:]; NL=torch.tensor([v in("\n","=") or v[0]=="<" for v in g.V],device=g.DEV); SP=torch.tensor([v in(" ","\n","=") or v[0]=="<" for v in g.V],device=g.DEV); T=x.shape[1]; I=torch.arange(T,device=g.DEV)
        for a in range(0,len(x),12):
            q=x[a:a+12]; b=lambda S:torch.cummax(torch.where(S[q],I[None].expand(len(q),T),0),1)[0]
            f=lambda s:(F.log_softmax(run(g,m,q,scope=s)[0].float(),-1).gather(2,y[a:a+12,:,None])[:,:,0]/-math.log(2)).cpu().numpy()
            z=f(None); li=f(I[None,None]>=b(NL)[:,:,None]); wo=f(I[None,None]>=b(SP)[:,:,None]); w=W[a:a+12].numpy(); yy=y[a:a+12].cpu().numpy()
            for t,u,v,s in zip(yy[w],(li-z)[w],(wo-li)[w],z[w]): e=G[g.V[t]]; e[0]+=1; e[1]+=u; e[2]+=v
        if k==0 or True:
            n="f103r"
            if fd.get(n)==k:
                s=next(s for n_,s,_ in g.P if n_==n); xx=g.seq(n,s,False)[:385]; p=torch.softmax(run(g,m,torch.tensor(xx[:-1],device=g.DEV)[None])[0][0],-1).cpu().numpy(); c=0; out=[]
                nl=[i for i,t in enumerate(xx) if g.V[t] in"\n="]; a,b=nl[3]+1,nl[4]+1
                for i in range(a,b): o=np.argsort(-p[i-1])[:3]; out.append((g.V[xx[i]],float(p[i-1][xx[i]]),[(g.V[t],float(p[i-1][t])) for t in o]))
                json.dump(out,open("mind/example.json","w")); print("".join(g.V[t] for t in xx[a:b])); print([(up.get(a,a),round(b,2),[(up.get(q,q),round(r,2)) for q,r in c]) for a,b,c in out][:20])
print("sign: uses, bits saved by earlier lines, by earlier words of the line"); 
for c,(n,u,v) in sorted(G.items(),key=lambda z:-z[1][1]/z[1][0]):
    if n>150: print(repr(up.get(c,c)),n,round(u/n,2),round(v/n,2),end=" | ")
