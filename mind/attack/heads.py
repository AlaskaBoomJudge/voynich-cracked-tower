"""Do the head groups only follow the slopes that were built in? And is h0.1 for word ends or for line ends?"""
import sys; sys.path.insert(0,"mind"); from lib import *; import torch.nn.functional as F
names=["this word","word before","rest of line","earlier lines","line's own start mark"]
LK=[];LS=[];LU=[];K=[]
for k in range(8):
    g,m=load("zl",f"f{k}_s1"); fd=g.folds(); X,W,M=windows(g,{n for n in fd if fd[n]==k}); X=X.to(g.DEV); W=W.to(g.DEV); x,y=X[:,:-1],X[:,1:]; B,T=x.shape; I=torch.arange(T,device=g.DEV); J=I[None,None]; TAG=torch.tensor([v[0]=="<" for v in g.V],device=g.DEV); NL=torch.tensor([v in"\n=" for v in g.V],device=g.DEV)|TAG; SEP=NL|torch.tensor([v==" " for v in g.V],device=g.DEV)
    bn=lambda S,x:torch.cummax(torch.where(S[x],I[None].expand(len(x),T),0),1)[0]
    torch.manual_seed(k); u=g.GPT(0).to(g.DEV); u.eval()
    def look(m):
        L=torch.zeros(3,4,5,device=g.DEV)
        for a in range(0,B,12):
            q=x[a:a+12]; w=W[a:a+12]; ws,ls=bn(SEP,q),bn(NL,q); pw=torch.gather(ws,1,(ws-1).clamp(min=0)); A=run(g,m,q,keep=True)[2] if m else None
            if A is None: d=(I[None]-I[:,None]).float(); sl=2.0**(-8*torch.arange(1,5,device=g.DEV)/4); s=torch.softmax((d[None]*sl[:,None,None]).masked_fill(d[None]>0,-1e9),-1)[None].expand(len(q),4,T,T); A=[s]*3
            R=[J>=ws[:,:,None],(J<ws[:,:,None])&(J>pw[:,:,None]),(J<=pw[:,:,None])&(J>=ls[:,:,None])&(J<ws[:,:,None]),J<ls[:,:,None],J==ls[:,:,None]]
            for l in range(3):
                for r,z in enumerate(R): L[l,:,r]+=(A[l]*z[:,None]).sum(-1).permute(0,2,1)[w].sum(0)
        return (L/W.sum()).cpu().numpy()
    with torch.no_grad():
        LK.append(look(m)); LS.append(look(None)); LU.append(look(u))
        # knock-outs by what comes next
        kinds={"space":y==g.ix[" "],"line end":(y==g.ix["\n"])|(y==g.ix["="]),"first sign of first word":NL[x]&~SEP[y],"first sign, other words":(x==g.ix[" "])&~SEP[y],"inside":~SEP[x]&~SEP[y]}; O=[torch.zeros(4,g.D//4,device=g.DEV) for _ in range(3)]
        def bits(kill=None,means=None):
            r=[]
            for a in range(0,B,12): r.append(F.log_softmax(run(g,m,x[a:a+12],kill=kill,means=means)[0].float(),-1).gather(2,y[a:a+12,:,None])[:,:,0]/-math.log(2))
            r=torch.cat(r); return np.array([r[W].mean().item()]+[r[W&z].mean().item() for z in kinds.values()])
        for a in range(0,B,12):
            o=run(g,m,x[a:a+12],keep=True)[3]
            for l in range(3): O[l]+=o[l].permute(0,2,1,3)[W[a:a+12]].sum(0)
        me={"h":[o/W.sum() for o in O]}; b=bits(); K.append([[bits({("h",l,h)},me)-b for h in range(4)] for l in range(3)]); share=[(W&z).sum().item() for z in kinds.values()]
K=np.array(K).mean(0); L,S,U=(np.mean(z,0) for z in(LK,LS,LU))
print("look shares in %:",names)
for h in range(4):
    print(f"head .{h}: slope alone",(100*S[0,h]).round(),"untrained",(100*U[0,h]).round())
    for l in range(3): print(f"   layer {l+1} trained",(100*L[l,h]).round())
print("share of attention that would have to move from slope-only to trained (all heads):",(np.abs(L-S)[...,:4].sum(-1)/2).round(2).tolist())
print("knock-outs, bits: all |",list(kinds)," counts",share)
for l in range(3):
    for h in range(4): print(f"h{l}.{h}",K[l,h].round(3))
