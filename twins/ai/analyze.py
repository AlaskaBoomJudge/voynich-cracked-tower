"""analyze.py: all measures for planted twins, real pairs and the Voynich pairs. Averages over copies."""
import sys,json,glob,re,numpy as np
from scipy.stats import rankdata
M=["cos","own","next","swap","hitL","hitB","shareL","shareB"]; SIGN=dict(cos=1,own=-1,next=-1,swap=-1,hitL=-1,hitB=-1,shareL=-1,shareB=-1)
def auc(a,b): r=rankdata(np.r_[a,b]); return (r[:len(a)].sum()-len(a)*(len(a)+1)/2)/(len(a)*len(b)) if len(a) and len(b) else np.nan
def share(a,b,na,nb):   # log2 odds for the true one at a-places and b-places
    q=na/(na+nb); H=-(q*np.log2(q)+(1-q)*np.log2(1-q)); return 1-(q*np.logaddexp2(0,-a).mean()+(1-q)*np.logaddexp2(0,-b).mean())/H
def one(f):
    z=np.load(f); z={k:z[k] for k in z.files}; L=[str(x) for x in z["L"]]; n=len(L); e=z["emb"]; e=e-e.mean(0); e/=np.linalg.norm(e,axis=1,keepdims=True); al,si=z["al"],z["si"]; I=[np.flatnonzero(al==i) for i in range(n)]; J=[np.flatnonzero(si==i) for i in range(n)]; out={k:np.full((n,n),np.nan) for k in M+["c_"+m for m in M]}
    LF,CF,CN,SF,SN=(z[k] for k in("LF","CF","CN","SF","SN")); cv=cc(json.load(open("twins/ai/%s.json"%TX)),L)
    for i in range(n):
        for j in range(i):
            if min(len(I[i]),len(I[j]))<5 or min(len(J[i]),len(J[j]))<5: continue
            a,b=I[i],I[j]; s,t=J[i],J[j]; na,nb=len(a),len(b)
            d1,d2=LF[a,i]-LF[a,j],LF[b,j]-LF[b,i]; n1,n2=SN[s,i]-SN[s,j],SN[t,j]-SN[t,i]; g1,g2=SF[s,i]-SF[s,j],SF[t,j]-SF[t,i]
            v=dict(cos=e[i]@e[j],own=(d1.mean()+d2.mean())/2,next=(n1.mean()+n2.mean())/2,hitL=auc(d1,-d2),hitB=auc(g1+n1,-(g2+n2)),shareL=share(d1,d2,na,nb),shareB=share(g1+n1,g2+n2,na,nb)); v["swap"]=v["own"]+v["next"]
            d1,d2=CF[a,i]-CF[a,j],CF[b,j]-CF[b,i]; n1,n2=CN[a,i]-CN[a,j],CN[b,j]-CN[b,i]
            w=dict(cos=cv[i,j],own=(d1.mean()+d2.mean())/2,next=(n1.mean()+n2.mean())/2,hitL=auc(d1,-d2),hitB=auc(d1+n1,-(d2+n2)),shareL=share(d1,d2,na,nb),shareB=share(d1+n1,d2+n2,na,nb)); w["swap"]=w["own"]+w["next"]
            for m in M: out[m][i,j]=out[m][j,i]=v[m]; out["c_"+m][i,j]=out["c_"+m][j,i]=w[m]
    return L,out,z
def cc(j,L):   # neighbor-count likeness, as in tinyai/maps.py
    from collections import Counter,defaultdict
    l=defaultdict(Counter); r=defaultdict(Counter)
    for _,P in j["PG"]:
        for ws,_,_ in P:
            for w in ws:
                q=["^"]+list(w)+["$"]
                for a,b in zip(q,q[1:]): r[a][b]+=1; l[b][a]+=1
    K=L+["^","$"]; X=[]
    for c in L:
        u=np.array([l[c][k] for k in K],float); v=np.array([r[c][k] for k in K],float); X.append(np.r_[np.sqrt(u/u.sum()),np.sqrt(v/max(v.sum(),1))])
    X=np.array(X); X-=X.mean(0); X/=np.linalg.norm(X,axis=1,keepdims=True); return X@X.T
def costume(z,L,p,par):   # first lines only: new shape p against its parents together; hit rate, before / before+after; AI and counts
    i=L.index(p); q=[L.index(c) for c in par]; al,top,si,st=z["al"],z["top"],z["si"],z["st"]; LS=lambda x:np.logaddexp2.reduce(x,axis=1)
    A=(al==i)&top; B=np.isin(al,q)&top; a=(si==i)&st; b=np.isin(si,q)&st
    if min(A.sum(),B.sum())<8 or min(a.sum(),b.sum())<5: return [np.nan]*4
    f=lambda F,N,m:(F[m,i]+N[m,i])-LS(F[m][:,q]+N[m][:,q]); g=lambda F,m:F[m,i]-LS(F[m][:,q])
    return [auc(g(z["LF"],A),g(z["LF"],B)),auc(f(z["SF"],z["SN"],a),f(z["SF"],z["SN"],b)),auc(g(z["CF"],A),g(z["CF"],B)),auc(f(z["CF"],z["CN"],A),f(z["CF"],z["CN"],B))]
VP=[("C","S"),("t","k"),("p","f"),("T","K"),("m","g"),("l","r"),("p","t"),("p","k"),("f","t"),("f","k")]
R={}
for TX,tag in [(a,b) for a in(sys.argv[1:] or ("twA","twB","twV","zl")) for b in("small","big")]:
    F=sorted(glob.glob(f"twins/ai/gpu/m_{TX}_{tag}_*.npz"))
    if not F: continue
    O=[one(f) for f in F]; L=O[0][0]; n=len(L); A={k:np.nanmean([o[1][k] for o in O],0) for k in O[0][1]}; S={k:np.nanstd([o[1][k] for o in O],0) for k in A}; j=json.load(open(f"twins/ai/{TX}.json")); pl=j.get("plants",[]); cnt=dict(zip(L,O[0][2]["count"]))
    par={}; [par.setdefault(b,set()).add(a) for a,b,*_ in pl]; root=lambda c:par.get(c,{c})
    q=set(map(frozenset,VP)); real=[(a,b) for a in range(n) for b in range(a) if not root(L[a])&root(L[b]) and np.isfinite(A["cos"][a,b]) and not(TX in("zl","twV") and frozenset((L[a],L[b])) in q)]
    print(f"\n=== {TX} {tag}: {len(F)} copies, {n} signs, {len(real)} real pairs"); r={}
    for m in M:
        for c in("","c_"):
            v=np.array([A[c+m][x] for x in real])*SIGN[m]; r[c+m]=v
    print("real pairs   "+"  ".join(f"{m}" for m in M)); 
    for c,nm in(("","AI    "),("c_","counts")): print(" ",nm,"closest/5%/median "+" | ".join(f"{m} {SIGN[m]*r[c+m].max():.2f}/{SIGN[m]*np.quantile(r[c+m],.95):.2f}/{SIGN[m]*np.median(r[c+m]):.2f}" for m in M))
    o=np.argsort(-r["cos"])[:4]; o2=np.argsort(-r["hitB"])[:4]; print("  closest real pairs: cos",[(L[real[x][0]],L[real[x][1]],round(float(r["cos"][x]),2)) for x in o],"hitB",[(L[real[x][0]],L[real[x][1]],round(float(-r["hitB"][x]),2)) for x in o2])
    todo=[(a,b,k,x,y) for a,b,k,x,y in pl]+([(a,b,"VOYNICH",cnt[a],cnt[b]) for a,b in VP] if TX in("zl","twV") else [])
    for a,b,k,x,y in todo:
        if a not in L or b not in L: continue
        i,l=L.index(a),L.index(b); print(f" {a}/{b} {k} ({x},{y})")
        for c,nm in(("","AI    "),("c_","counts")): print("    ",nm," ".join(f"{m} {A[c+m][i,l]:.2f}+-{S[c+m][i,l]:.2f}[{100*np.mean(r[c+m]>=SIGN[m]*A[c+m][i,l]):.0f}%]" for m in M))
        R[f"{TX}|{tag}|{a}/{b}|{k}"]={c+m:[float(A[c+m][i,l]),float(S[c+m][i,l]),float(np.mean(r[c+m]>=SIGN[m]*A[c+m][i,l]))] for c in("","c_") for m in M}
    C=[("p","tk"),("f","tk"),("p","k"),("p","t")] if TX in("zl","twV") else [("W",[a for a,b,k,*_ in pl if k=="shared"])]
    un=[c for c in L if c not in par and c not in {a for a,*_ in pl}] if TX!="zl" else list("oeydaCilkrnqtSs"); T=[(x,(a,b)) for x in un for ai,a in enumerate(un) for b in un[:ai] if x not in(a,b) and not(set((x,a,b))<=set("tkpf"))]
    N=np.nanmean([[costume(o[2],L,x,q2) for x,q2 in T] for o in O],0); print(" first lines only, hit rate AI before / before+after, counts before / before+after. Real sign against two real others: lowest",np.nanmin(N,0).round(2),"5%",np.nanquantile(N,.05,axis=0).round(2),"median",np.nanmedian(N,0).round(2))
    for p,q2 in C: v=np.nanmean([costume(o[2],L,p,q2) for o in O],0); print("   ",p,"against",*q2,v.round(2)); R[f"{TX}|{tag}|costume {p}|{''.join(q2)}"]=v.tolist()
json.dump(R,open("twins/ai/results.json","w"),indent=0)
