"""Astra 81: take out the middle (starless) entry on 106v and 113r; words above and below are 202/204 and 254/255. How special?"""
import csv,json,numpy as np; from collections import defaultdict
S=defaultdict(list)
for r in csv.DictReader(open("sheet_survey/star_clues/placement.csv",encoding="utf8")): S[r["p"]].append(int(float(r["start"])))
j=dict(json.load(open("tinyai/zl.json"))["PG"]); GAP={"f106v":22,"f113r":25}; rng=np.random.default_rng(1); PV={}
print("side   entries  words above/below the middle entry   difference   entry orders shuffled: median difference, share this even")
rows=[]
for p in S:
    n=[len(x[0]) for x in j[p]]; g=[sum(len(w) for w in x[0]) for x in j[p]]; st=sorted(set(S[p])|({GAP[p]} if p in GAP else set())); st[0]=1; e=st[1:]+[len(n)+1]
    for tag in ("real","no gap") if p in GAP else ("real",):
        a=st if tag=="real" else [x for x in st if x!=GAP[p]]; b=a[1:]+[len(n)+1]; E=np.array([sum(n[x-1:y-1]) for x,y in zip(a,b)]); L=np.array([sum(g[x-1:y-1]) for x,y in zip(a,b)]); k=len(E)
        if k%2: m=k//2; up,dn=E[:m].sum(),E[m+1:].sum(); f=lambda q:abs(q[:m].sum()-q[m+1:].sum())
        else: m=k//2; up,dn=E[:m].sum(),E[m:].sum(); f=lambda q:abs(q[:m].sum()-q[m:].sum())
        d=abs(up-dn); z=np.array([f(rng.permutation(E)) for _ in range(20000)])
        if tag=="real" and p in GAP: PV[p]=np.mean(z<=d); print("  lengths",p,E.tolist())
        print(f"{p:6s} {k:3d}  {up:4d}/{dn:<4d} {d:4d}   median {np.median(z):4.0f}  share {np.mean(z<=d):.3f} {'<- starless middle' if p in GAP and tag=='real' else tag if tag!='real' else ''}")
        if tag=="real": rows.append((p,d,np.mean(z<=d)))
o=[r for r in rows if r[0] not in GAP]; print("other sides within 2 words:",[r[0] for r in o if r[1]<=2],"of",len(o),"| within 5%:",sum(r[2]<=.05 for r in o),"| mean share",round(np.mean([r[2] for r in o]),2))
print("both gaps this even, entries shuffled:",np.prod(list(PV.values())))
# other starting points: is it the middle because lines are even? what would lines give, and shifting which entry is taken out
for p,gl in GAP.items():
    st=sorted(set(S[p])|{gl}); nx=[x for x in st if x>gl][0]; N=len(j[p]); print(p,"lines above",gl-1,"below",N-nx+1,"| taking the entry out matters: with it on top",sum(len(x[0]) for x in j[p][:nx-1]),"/",sum(len(x[0]) for x in j[p][nx-1:]))
