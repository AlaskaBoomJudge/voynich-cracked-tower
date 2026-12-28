"""tables from out_*.json: show.py > run.txt"""
import json,os,sys; import numpy as np
sys.path.insert(0,"lettersum"); O="lettersum/"; KINDS=["S2 first sign","S1 five signs","full sum"]; FORMS=["A own first word","B paragraph line 1","C page line 1","D whole first line"]
V2N=[f"V2|{l} {u}|{d}" for l in("sign","word") for u in("page","sheet side","sheet") for d in("start","end")]
def nm(c):
    a,b,f=c.split("|"); return c if a=="V2" else f"{dict(odd='odd word',fit='fit',sec='fit, section swap')[a]}, {KINDS[int(b)] if b in'012' else 'fixed table '+b[4]+' from '+dict(s='start',e='end')[b[5]] if a=='odd' else 'fixed table '+b[4]}, {FORMS[int(f)]}"
P=json.load(open(O+"out_plant.json")); C=list(P["null"][0]); N=np.array([[x[c] for c in C] for x in P["null"]]); mu,sd=N.mean(0),N.std(0)+1e-9; rng=np.random.default_rng(0)
v0=np.array([x["z"] for x in P["v2"] if x["a"][1]==0]); mx=np.maximum(((N-mu)/sd).max(1),np.nan_to_num(v0[rng.integers(len(v0),size=len(N))]).max(1)); th=float(np.quantile(mx,.95)); ST={c:(m,s) for c,m,s in zip(C,mu,sd)}
print(f"PLANTED TEXTS. Found = beats the .05 mark of the best of all {len(C)+12} columns: {th:.2f} null standard units ({len(N)} shuffled texts). right = learned table names the same place for at least 80% of key words on unseen sheets")
print("null scores of learned tables, mean and spread: "+"; ".join(f"{c} {ST[c][0]:+.2f} {ST[c][1]:.2f}" for c in C if "look" not in c))
G={}; none=0
for x in P["plant"]:
    if "none" in x: none+=1; continue
    v,f,k,w,d,q,s=x["a"]
    for chk in("odd","fit"):
        if chk in x: m,sg=ST[f"{chk}|{k}|{f}"]; G.setdefault((chk,k,f,w,d,q),[]).append((((x[chk]["z"]-m)/sg)>th,x[chk]["same"]>=.8,min(x[chk]["halves"])>0,min(x[chk]["beat"])>-1,x["chance_over"]))
print("no usable made-up table:",none)
f=lambda c:"  -  " if not c else f"{sum(x[0] for x in c):2d}/{len(c)}({sum(x[1] for x in c)})"
print("\nODD WORD, found/planted (right table)\n"+" "*42+"  ".join(f"{n:>13s}" for n in("+1.4","+1.0","+0.4","+0.14","+1.0, 1/5 off")))
for k in range(3):
    for r in range(4): print(f"{KINDS[k]:14s} {FORMS[r]:22s}     "+"  ".join(f"{f(sum((G.get(('odd',k,r,w,d,q),[]) for w in(0,1)),[])):>13s}" for d,q in((1.4,0),(1.0,0),(.4,0),(.14,0),(1.0,.2))))
print("\nFIT, found/planted (right table)\n"+" "*42+"  ".join(f"{n:>16s}" for n in("small sums","wide sums","small, 1/5 off","wide, 1/5 off"))+"   small = chance sums past the end 1-5% of lines, wide 8-25%")
for k in range(3):
    for r in range(4): print(f"{KINDS[k]:14s} {FORMS[r]:22s}     "+"  ".join(f"{f(G.get(('fit',k,r,w,1.0,q),[])):>16s}" for w,q in((0,0),(1,0),(0,.2),(1,.2))))
a=[y for v in G.values() for y in v]; b=[y for y in a if y[0]]; print(f"\nsearch ended at or above the planted table's own training score in both halves: {np.mean([y[3] for y in a]):.0%} of {len(a)} searches")
print("\nV2, a table per page / sheet side / sheet (from first sign), no table learned: found at the same mark")
for u,n in enumerate(("page","sheet side","sheet")): print(f"  table changes by {n:10s} "+"  ".join(f"+{d}: {sum(max(x['z'])>th for x in P['v2'] if x['a'][0]==u and x['a'][1]==d)}/10" for d in(0,.4,1.0,1.4)))
R={}
for ver in("ZL","IT"):
    if not os.path.exists(O+f"out_{ver}.json"): continue
    X=json.load(open(O+f"out_{ver}.json")); r=X["real"]; q=np.array(X["v2"]); n=len(X["null"]); A=np.array([[x[c] for c in r] for x in [r]+X["null"]]); cs=list(r); m=[i for i,c in enumerate(cs) if c[:3]!="sec"]; se=[i for i,c in enumerate(cs) if c[:3]=="sec"]
    A=np.hstack([A,q[:n+1]]); cs+=V2N; m+=range(len(r),len(cs)); z=(A-A[1:].mean(0))/(A[1:].std(0)+1e-9); one=(A[1:]>=A[0]).mean(0); R[ver]=dict(zip(cs,z[0]))
    p=lambda idx:((z[1:][:,idx].max(1)>=z[0,idx].max()).sum()+1)/(n+1)
    print(f"\n===== {ver}: main family, {len(m)} columns, best of all corrected p {p(m):.3f}; fit with swaps inside the section, {len(se)} columns, p {p(se):.3f}")
    for lab,h in(("odd word","odd"),("fit, swap inside page","fit"),("fit, swap inside section","sec")):
        print(f"{lab}: z against {n} shuffles (one-column p) [two halves, raw] | share of lines with the sum past the end")
        for k in range(3):
            for g in range(4): c=f"{h}|{k}|{g}"; i=cs.index(c); M=X["more"][c]; pl=np.array(M["places"]); print(f"   {KINDS[k]:14s} {FORMS[g]:20s} z {z[0,i]:+.2f} (p {one[i]:.3f}) [{M['halves'][0]:+.1f} {M['halves'][1]:+.1f}] past end {M['over']:.1%} | places 0..9: "+" ".join(f"{100*x/pl.sum():.0f}" for x in pl[:10]))
        L=[i for i,c in enumerate(cs) if c[:3]==h and "look" in c]; b=L[int(np.argmax(z[0,L]))]; print(f"   fixed tables by look: best {nm(cs[b])} z {z[0,b]:+.2f} (one-column p {one[b]:.3f})")
    print("V2 table-free: "+"; ".join(f"{c[3:]} {R[ver][c]:+.1f}" for c in V2N)); i=[cs.index(c) for c in V2N]; print(f"   V2 alone, best of 12: p {p(i):.3f}")
    w=np.array(X["wrap"]); zz=(w-w[1:].mean(0))/w[1:].std(0); print(f"side, fixed tables with wrapping, {w.shape[1]} columns: best z {zz[0].max():+.2f}, corrected p {((zz[1:].max(1)>=zz[0].max()).sum()+1)/len(w):.3f}")
    print("side, do pointed-at words (tables of the fit check) differ as a group: "+"; ".join(f"{KINDS[int(k[0])]} {FORMS[int(k[2])][0]} z {v[0]:+.1f} p {v[1]:.3f}" for k,v in X["group"].items()))
    print("tables learned by the fit check, both halves:"); 
    for c in ("fit|0|0","fit|1|0","fit|2|0"): print("   ",nm(c),"|",*(" ".join(f"{s}{v}" for s,v in zip(X["sg"]+["?"],t) if v)+" |" for _,t in X["more"][c]["T"]))
if len(R)==2:
    b=[c for c in R["ZL"] if c[:3]!="sec"]; print("\nbest five of ZL, and the same in IT2a: "+"; ".join(f"{nm(c)} {R['ZL'][c]:+.2f} / {R['IT'][c]:+.2f}" for c in sorted(b,key=lambda c:-R["ZL"][c])[:5]))
