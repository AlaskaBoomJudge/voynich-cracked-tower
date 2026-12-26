"""What does the AI use to tell the two shapes apart? Hit rate from signs before only. page = only places on the same page are compared; chain1..4 = letter chains; place = first line, line start/end word, word start/end, by counts."""
import sys;sys.path.insert(0,"twins/ai")
import json,glob,numpy as np
from collections import defaultdict,Counter
import analyze_lib as al
from scipy.stats import rankdata
FL={k:json.load(open("twins/ai/folds%s.json"%k)) for k in("","_latin")}
def run(TX):
    f=FL["_latin" if TX in("twA","twB") else ""]
    j=json.load(open(f"twins/ai/{TX}.json")); PG=j["PG"]; S={}
    for n,L in PG:
        s=["<pg>","<U>"]; q=[None,None]
        for li,(l,t,e) in enumerate(L):
            for wi,w in enumerate(l):
                w=list(w); s+=w+["=" if e and wi==len(l)-1 else "\n" if wi==len(l)-1 else " "]; q+=[(t,wi==0,wi==len(l)-1,i==0,i==len(w)-1) for i in range(len(w))]+[None]
        if len(s)>2: S[n]=(s,q)
    VP=[("C","S"),("t","k"),("p","f"),("T","K"),("m","g"),("l","r")] if TX=="zl" else [(a,b) for a,b,k,*_ in j["plants"] if k!="shared"]+([("e","i"),("a","o"),("b","p")] if TX in("twA","twB") else [])
    R=defaultdict(list)
    for F in sorted(glob.glob(f"twins/ai/gpu/m_{TX}_small_*.npz")):
        fo=int(F.split("_")[-2]); z=np.load(F); L=[str(x) for x in z["L"]]; LF,ai=z["LF"],z["al"]; te=[n for n,_ in PG if n in S and f[n]==fo]
        C=[defaultdict(Counter) for _ in range(5)]; Q=defaultdict(Counter)
        for n,(s,q) in S.items():
            if f[n] in(fo,(fo+1)%8): continue
            for p in range(2,len(s)):
                for k in range(5):
                    if p>=k: C[k][tuple(s[p-k:p])][s[p]]+=1
                if q[p]: Q[q[p]][s[p]]+=1
        def odds(D,ctx,a,b,N):   # fallback chain for one pair
            r=.5
            for k in range(N+1):
                c=D[k].get(tuple(ctx[len(ctx)-k:])) 
                if c and c[a]+c[b]: t=c[a]+c[b]; r=(c[a]+2*r)/(t+2)
            return np.log2(r/(1-r))
        occ={c:[(n,p) for n in te for p,x in enumerate(S[n][0]) if x==c and p>=3] for c in L}
        for a,b in VP:
            if a not in L or b not in L: continue
            i,l=L.index(a),L.index(b); A,B=occ[a],occ[b]; assert len(A)==(ai==i).sum(),(TX,a,len(A),(ai==i).sum()); da=(LF[ai==i][:,i]-LF[ai==i][:,l]); db=(LF[ai==l][:,i]-LF[ai==l][:,l])
            def both(x,y):
                x,y=np.array(x),np.array(y); w=v=0
                for n in te:
                    u=[k for k,(m,_) in enumerate(A) if m==n]; t=[k for k,(m,_) in enumerate(B) if m==n]
                    if u and t: c=len(u)*len(t); v+=c*al.auc(x[u],y[t]); w+=c
                return al.auc(x,y),v/w if w else np.nan
            r=dict(AI=both(da,db))
            for N in(1,2,3,4): r[f"chain{N}"]=both([odds(C,S[n][0][max(0,p-N):p],a,b,N) for n,p in A],[odds(C,S[n][0][max(0,p-N):p],a,b,N) for n,p in B])
            pl=lambda n,p:np.log2((Q[S[n][1][p]][a]+1)/(Q[S[n][1][p]][b]+1)); r["place"]=both([pl(*o) for o in A],[pl(*o) for o in B]); R[a,b].append([v for k in r for v in r[k]]); K=list(r)
    print(TX,"hit rate over all places / within a page"); [print("  ",*k,"  ".join(f"{n} {x[2*q]:.2f}/{x[2*q+1]:.2f}" for q,n in enumerate(K))) for k,v in R.items() for x in [np.nanmean(v,0)]]
for T in sys.argv[1:] or("twA","twB","twV","zl"): run(T)
