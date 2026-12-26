import sys; sys.path.insert(0,"mind"); from lib import *; import json,torch.nn.functional as F
from collections import Counter,defaultdict
txt,name=sys.argv[1:3]; g,m=load(txt,name); fo=int(re.search(r"f(\d)",name)[1]); fd=g.folds(); te=[n for n in fd if fd[n]==fo]; X,W,M=windows(g,set(te)); X=X.to(g.DEV); W=W.to(g.DEV); V=g.V; H,LAY=g.HEADS,g.LAY
SEP=torch.tensor([v in(" ","\n","=") for v in V],device=g.DEV); NL=torch.tensor([v in("\n","=") for v in V],device=g.DEV); TAG=torch.tensor([v[0]=="<" for v in V],device=g.DEV)
x,y=X[:,:-1],X[:,1:]; B,T=x.shape; out={"name":name,"txt":txt,"n":int(W.sum())}
bnd=lambda S:torch.cummax(torch.where(S[x],torch.arange(T,device=x.device)[None].expand(B,T),0),1)[0]   # last boundary at or before i
ws,ls=bnd(SEP|TAG),bnd(NL|TAG); I=torch.arange(T,device=x.device); J=I[None,None]; own=(J==I[None,:,None]).expand(B,T,T)
scopes={"itself":own,"word":J>=ws[:,:,None],"line":J>=ls[:,:,None]}
kind=torch.where(SEP[y],0,torch.where(SEP[x]|TAG[x],1,2)); wk=[W&(kind==k) for k in range(3)]
def bits(**k):
    r=torch.zeros(4)
    n=torch.zeros(4)
    for a in range(0,B,16):
        kk=dict(k); 
        if kk.get("scope") is not None: kk["scope"]=kk["scope"][a:a+16]
        lp=F.log_softmax(run(g,m,x[a:a+16],**kk)[0].float(),-1).gather(2,y[a:a+16,:,None])[:,:,0]/-math.log(2)
        for q,w in enumerate([W]+wk): r[q]+=lp[w[a:a+16]].sum().cpu(); n[q]+=w[a:a+16].sum().cpu()
    return (r/n).tolist()
with torch.no_grad():
    base=bits(); out["base"]=base; out["scope"]={k:bits(scope=s) for k,s in scopes.items()}
    hm=[torch.zeros(H,g.D//H,device=g.DEV) for _ in range(LAY)]; mm=[torch.zeros(g.D,device=g.DEV) for _ in range(LAY)]; look=torch.zeros(LAY,H,7,device=g.DEV); RES=[[] for _ in range(LAY+1)]; NE=[[] for _ in range(LAY)]
    # relation of j to i: 0 itself 1 one before 2 earlier in word 3 the space/edge before the word 4 the word before 5 rest of line 6 earlier lines
    pw=torch.gather(ws,1,(ws-1).clamp(min=0))
    rel=torch.full((B,T,T),6,dtype=torch.int8,device=g.DEV); rel[(J>=ls[:,:,None]).expand(B,T,T)]=5; rel[((J>pw[:,:,None])&(J<ws[:,:,None]))]=4; rel[(J>ws[:,:,None]).expand(B,T,T)]=2; rel[J==ws[:,:,None]]=3; rel[(J==I[None,:,None]-1).expand(B,T,T)]=1; rel[own]=0
    N=W.sum()
    for a in range(0,B,16):
        w=W[a:a+16]; _,R,A,O,Ne=run(g,m,x[a:a+16],keep=True)
        for l in range(LAY):
            hm[l]+=O[l].permute(0,2,1,3)[w].sum(0); mm[l]+=Ne[l][1][w].sum(0)
            for r in range(7): look[l,:,r]+=(A[l]*(rel[a:a+16]==r)[:,None]).sum(-1).permute(0,2,1)[w].sum(0)
            NE[l].append(Ne[l][0][w].half().cpu())
        for l in range(LAY+1): RES[l].append(R[l][w].float().cpu())
    means={"h":[h/N for h in hm],"m":[q/N for q in mm]}; out["look"]=(look/N).tolist()
    out["kill"]={**{f"h{l}.{h}":[p-q for p,q in zip(bits(kill={("h",l,h)},means=means),base)] for l in range(LAY) for h in range(H)},**{f"m{l}":[p-q for p,q in zip(bits(kill={("m",l)},means=means),base)] for l in range(LAY)}}
    out["killall"]={f"heads{l}":[p-q for p,q in zip(bits(kill={("h",l,h) for h in range(H)},means=means),base)] for l in range(LAY)}
    # ---- probes
    lab=defaultdict(list); pgid=[]; info={}
    for n,s,WW in g.P:
        if n not in te: continue
        t=[]; top=True
        lines=next(L for nn_,L in g.PG if nn_==n)
        for li,wi,w_,a0,b0 in WW:
            for q in range(a0,b0): t.append((min(q-a0,6),min(wi,9),int(lines[li][1]),q-a0==len(w_)))
        info[n]=[(0,0,0,0)]*2+t
    wc=W.cpu().numpy(); xc=x.cpu().numpy()
    for b,(n,a) in enumerate(M):
        for q in np.flatnonzero(wc[b]):
            z=info[n][a+q]; lab["place in word"].append(z[0]); lab["word number in line"].append(z[1]); lab["first line of a paragraph"].append(z[2]); lab["style A or B"].append({"A":0,"B":1}.get(g.meta[n].get("L"),-1)); lab["scribe"].append(int(g.meta[n]["H"]) if str(g.meta[n].get("H")).isdigit() else -1); pgid.append(te.index(n)); lab["sign"].append(xc[b,q])
    pgid=np.array(pgid); rng=np.random.default_rng(1); sh=sorted({str(g.sheet(n)) for n in te}); hold={n for n in te if sh.index(str(g.sheet(n)))%2}; tr=np.array([te[p] not in hold for p in pgid]); Rr=[torch.cat(r).numpy() for r in RES]; S1=np.eye(len(V),dtype=np.float32)[np.array(lab["sign"])]; pr={}
    for k in lab:
        if k=="sign" or (txt!="zl" and k in("style A or B","scribe")): continue
        t=np.array(lab[k]); ok=t>=0; cl=[c for c in np.unique(t[ok]) if ((t==c)&tr).sum()>50 and ((t==c)&~tr).sum()>50]; ok&=np.isin(t,cl)
        if len(cl)<2: continue
        r=[]
        for Z in [S1]+Rr[1:]:   # balanced accuracy: each class counts the same
            a=ok&tr; mu,sd=Z[a].mean(0),Z[a].std(0)+1e-4; Q=np.c_[(Z-mu)/sd,np.ones(len(Z))]; Y=(t[:,None]==np.array(cl)).astype(np.float32); wt=1/np.array([(t[a]==c).mean() for c in cl]); sw=(Y[a]*wt).sum(1); Qa=Q[a]; be=np.linalg.solve((Qa*sw[:,None]).T@Qa+10*np.eye(Q.shape[1]),(Qa*sw[:,None]).T@Y[a]); pd=(Q[ok&~tr]@be).argmax(1); tt=np.searchsorted(cl,t[ok&~tr]); r.append(float(np.mean([(pd[tt==c]==c).mean() for c in range(len(cl))])))
        pr[k]=dict(classes=len(cl),sign_only=r[0],layers=r[1:])
    out["probe"]=pr
    # ---- copy test
    rg=np.random.default_rng(2); f1=[];f2=[];fo_=[]
    for n,s,WW in g.P:
        if n not in te or len(WW)<60: continue
        L=[]; 
        for a in rg.choice(len(WW)-59,min(3,len(WW)-59),replace=False):
            q=[g.ix[c] for w in WW[a:a+30] for c in s[w[3]:w[4]]]; o=[g.ix[c] for w in WW[a+30:a+60] for c in s[w[3]:w[4]]]
            def go(p): z=torch.tensor([[0,3]+p+q],device=g.DEV)[:,-T:]; lp=F.log_softmax(run(g,m,z)[0].float(),-1)[0]; t=z[0,1:]; return (-lp[:-1].gather(1,t[:,None])[-len(q):,0]/math.log(2)).mean().item()
            f1.append(go(o)); f2.append(go(q))
    out["copy"]=[float(np.mean(f1)),float(np.mean(f2))]
    # ---- neurons: which one-line rule does each follow best
    s=np.array(lab["sign"]); prev=np.r_[-1,s[:-1]]; pw_=np.array(lab["place in word"]); feats={**{f"sign is {v!r}":s==i for i,v in enumerate(V) if (s==i).sum()>150},"first line of a paragraph":np.array(lab["first line of a paragraph"])==1,"first word of a line":np.array(lab["word number in line"])==0,"style B":np.array(lab["style A or B"])==1,"first sign of a word":pw_==0,"5 or more signs into a word":pw_>=4}
    K=list(feats); Fm=np.array([feats[k] for k in K],np.float32); Fm=(Fm-Fm.mean(1,keepdims=True))/(Fm.std(1,keepdims=True)+1e-9); tot=[]
    for l in range(LAY):
        Z=torch.cat(NE[l]).float().numpy(); Z=(Z-Z.mean(0))/(Z.std(0)+1e-6); C=Fm@Z/len(Z); b=np.abs(C).argmax(0); tot+=[(float(abs(C[b[i],i])),l,i,K[b[i]]) for i in range(Z.shape[1])]
    out["neurons"]=sorted(tot,reverse=True)[:40]; out["neuron_kinds"]=Counter(k if not k.startswith("sign") else "one sign" for c,_,_,k in tot if c>.6); out["neuron_clear"]=sum(c>.6 for c,*_ in tot)/len(tot)
json.dump(out,open(f"mind/{txt}_{name}.json","w")); f=lambda a:" ".join(f"{q:.3f}" for q in a)
print(name,"layers",LAY,"signs",out["n"],"bits (all, word end, first sign, inside)",f(base)); print(" sees only:",{k:round(v[0]-base[0],3) for k,v in out["scope"].items()}); 
for k,v in {**out["kill"],**out["killall"]}.items(): l=" look "+" ".join(f"{100*q:.0f}" for q in out["look"][int(k[1])][int(k[3])]) if k[0]=="h" and k[1].isdigit() else ""; print("  ",k,f(v),l)
print(" probes",{k:(v["classes"],round(v["sign_only"],2),[round(q,2) for q in v["layers"]]) for k,v in pr.items()}); print(" copy",[round(q,2) for q in out["copy"]]," neurons clear",round(out["neuron_clear"],2),dict(out["neuron_kinds"]),flush=True)
