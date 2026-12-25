"""rerun of key figures; own independent link; per-sheet spread; direct 'would it have fitted' test; own-first-word placebo"""
import sys; sys.path.insert(0,"..")
import numpy as np, score
from voy import build
from scipy.stats import rankdata,t as tt
rg=np.random.default_rng(5)
def own(o,med,wkey):
    """independent: room = median right edge of 3 lines above and 3 below (not next) minus own; ink filled ignored; ranks inside page"""
    A=[]
    for q,x in enumerate(o):
        L=x["lines"]; good=lambda d:d["ok"] and not d["end"] and not d["draw"]
        for i in range(len(L)-1):
            if not good(L[i]) or not L[i+1]["ok"] or L[i+1]["draw"]: continue
            J=[L[j]["R"] for j in range(max(0,i-3),min(len(L),i+5)) if j not in(i,i+1) and good(L[j])]
            JC=[L[j]["C"] for j in range(max(0,i-3),min(len(L),i+5)) if j not in(i,i+1) and good(L[j])]
            if len(J)<3: continue
            v=L[i+1][wkey]
            if v!=v: continue
            room=np.median(J)-L[i]["R"]; sh=np.median(JC)-L[i]["C"]
            if abs(room)>70: continue
            A.append((q,room,sh,v,x["sheet"]))
    return A
def rk(A,col):
    q=np.array([a[0] for a in A]); s=np.array([a[1] if col=="room" else a[2] if col=="short" else a[1]+a[2] for a in A],float); w=np.array([a[3] for a in A],float)
    k=np.zeros(len(q),bool)
    for p in set(q):
        m=q==p
        if m.sum()<5: continue
        k|=m; s[m]=(rankdata(s[m])-(m.sum()+1)/2)/m.sum(); w[m]=(rankdata(w[m])-(m.sum()+1)/2)/m.sum()
    q,s,w=q[k],s[k],w[k]; r=score.corr(s,w); h=0
    for _ in range(999):
        v=w.copy()
        for p in set(q): m=np.where(q==p)[0]; v[m]=w[rg.permutation(m)]
        h+=score.corr(s,v)>=r
    return "%+.3f p %.3f n %d"%(r,(h+1)/1000,len(q))
for code in("ZL","IT"):
    for s,sec in(("3","S"),("2",None),("1",None)):
        o,inf=build(code,s,sec); med=inf["med"]; T=score.table(o,med); sh=[x["sheet"] for x in o]; f=score.full(T,sh)
        S=score.center(T[:,0],T[:,2]+T[:,3]); W=score.center(T[:,0],T[:,4]); ss=np.array([sh[int(q)] for q in T[:,0]])
        rs=[(u,score.corr(S[ss==u],W[ss==u]),int((ss==u).sum())) for u in sorted(set(ss)) if (ss==u).sum()>=20]
        v=np.array([a[1] for a in rs]); n=len(v); hw=tt.ppf(.975,n-1)*v.std(ddof=1)/n**.5
        print(code,s,sec,"RERUN r %.3f [%.3f,%.3f] p %.3f n %d"%(f["r"],f["lo"],f["hi"],f["p"],f["n"]),"| by sheet",[(a,round(b,2),c) for a,b,c in rs],"t-range %.3f to %.3f"%(v.mean()-hw,v.mean()+hw))
        for k in("W","Wbox"):
            A=own(o,med,k); print("   own rank link",k,{c:rk(A,c) for c in("room","short","both")})
        # leaving out most extreme: sheet jackknife handled above; own-first placebo
        for x in o:
            for a,b in zip([None]+x["lines"],x["lines"]): b["own"]=a["W"] if a else np.nan
        f=score.full(score.table(o,med,"own"),sh); print("   own first word r %.3f [%.3f,%.3f] one-sided p %.3f"%(f["r"],f["lo"],f["hi"],f["p"]),flush=True)
