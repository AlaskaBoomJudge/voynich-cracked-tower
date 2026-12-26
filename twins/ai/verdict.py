"""verdict.py: applies the rules of PROTOCOL.md word for word. Found / half / missed for each plant, then the place of each Voynich pair."""
import sys;sys.path.insert(0,"twins/ai")
import json,glob,numpy as np
import analyze_lib as al
MM=["cos","swap","next","own","hitL","hitB","shareB"]; SG=al.SIGN; LAT={}; D={}
def load(TX,tag):
    al.TX=TX; F=sorted(glob.glob(f"twins/ai/gpu/m_{TX}_{tag}_*.npz"))
    if not F: return None
    O=[al.one(f) for f in F]; L=O[0][0]; j=json.load(open(f"twins/ai/{TX}.json")); pl=j.get("plants",[]); par={}; [par.setdefault(b,set()).add(a) for a,b,*_ in pl]; root=lambda c:par.get(c,{c}); vp=set(map(frozenset,al.VP)); X=[o[1] for o in O]
    A={k:np.nanmean([x[k] for x in X],0) for k in X[0]}; n=len(L)
    real=[(a,b) for a in range(n) for b in range(a) if not root(L[a])&root(L[b]) and np.isfinite(A["cos"][a,b]) and not(TX in("zl","twV") and frozenset((L[a],L[b])) in vp)]
    return dict(L=L,A=A,X=X,pl=pl,real=real,n=len(F))
for TX in("twA","twB","twV","zl"):
    for tag in("small","big"):
        d=load(TX,tag)
        if d: D[TX,tag]=d
g=lambda d,m,a,b:SG[m.replace("c_","")]*d["A"][m][d["L"].index(a),d["L"].index(b)]   # bigger = closer
def grade(d,m,a,b):
    v=g(d,m,a,b); r=np.array([SG[m.replace("c_","")]*d["A"][m][x] for x in d["real"]]); f=np.mean(r>=v)
    return "nan" if not np.isfinite(v) else "FOUND" if f==0 else "missed" if f>=.05 else "half"
print("PLANTS: grade by AI (value) / by counts (value)")
for (TX,tag),d in D.items():
    if TX=="zl": continue
    print(f"\n{TX} {tag}, {d['n']} copies, {len(d['real'])} real pairs")
    for a,b,k,x,y in d["pl"]:
        if a in d["L"] and b in d["L"]: print(f"  {a}/{b} {k:11s} "+"  ".join(f"{m} {grade(d,m,a,b)} {abs(g(d,m,a,b)) if m!='cos' else g(d,m,a,b):.2f}/{grade(d,'c_'+m,a,b)} {abs(g(d,'c_'+m,a,b)) if m!='cos' else g(d,'c_'+m,a,b):.2f}" for m in("cos","swap","hitL","hitB")))
print("\nVOYNICH: against the farthest free twin of like count (Latin AND text V) and the closest real Latin pair; small copies")
KIND={"CS":("free 70/30","free 50/50"),"tk":("free 70/30","free 50/50"),"lr":("free 70/30","free 50/50"),"TK":("free 50/50",),"pf":("free 79/21",),"mg":("free 88/12",)}
S={t:D[t,"small"] for t in("twA","twB","twV")}
def twins(q,m):
    o=[]
    for t,d in S.items():
        for a,b,k,x,y in d["pl"]:
            if k not in KIND[q]: continue
            rare=min(x,y)<2000
            if q=="TK" and not rare or q in("CS","tk","lr") and rare: continue
            o.append(g(d,m,a,b))
    return o
for q in KIND:
    a,b=q
    for src in("zl","twV"):
        d=D[src,"small"]
        if a not in d["L"] or b not in d["L"]: continue
        out=[]
        for m in("cos","swap","hitL","hitB","c_cos","c_swap","c_hitL","c_hitB"):
            v=g(d,m,a,b); far=min(twins(q,m)); near=max(SG[m.replace("c_","")]*S[t]["A"][m][x] for t in("twA","twB") for x in S[t]["real"]); out.append(f"{m} {abs(v):.2f} [{'like free twin' if v>=far else 'like two letters' if v<=near else 'between'}; twin edge {abs(far):.2f}, letter edge {abs(near):.2f}]")
        print(f"  {a}/{b} in {src}:"); [print("      ",o) for o in out]
