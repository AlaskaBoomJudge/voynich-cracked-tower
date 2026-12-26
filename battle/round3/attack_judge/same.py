"""(c) old programs: every stored number of round two against round three; sheet redraws; detective; are cached texts reproducible?"""
import pickle,math,numpy as np; from pathlib import Path
B=Path(__file__).resolve().parents[2]; ld=lambda p:pickle.load(open(B/p,"rb"))
r2,m2=ld("round2/judge1_main.pkl"); r3,m3=ld("round3/judge1_main.pkl")
for r in r2:
    d=[k for k in r2[r] if k not in r3[r] or not np.allclose(r2[r][k],r3[r][k],rtol=1e-9)]; print("ruler",r,len(r2[r]),"old tests, changed",len(d),d[:8])
for k in m2:
    if k not in m3: print("not in round three:",k) if k[1]=="A1" else 0; continue
    a,b=m2[k],m3[k]; bad=[n for n in range(min(len(a),len(b))) if any(t not in b[n] or not (math.isclose(v,b[n][t],rel_tol=1e-9,abs_tol=1e-12) or (v!=v and b[n][t]!=b[n][t])) for t,v in a[n].items())]
    if bad or k[1]=="A1": print(k,"texts",len(a),len(b),"with any different number:",len(bad),{t[1] for n in bad for t,v in a[n].items() if not math.isclose(v,b[n].get(t,9e9),rel_tol=1e-9) and v==v} if len(bad) and len(bad)<9 else "")
s2,z2=ld("round2/judge1_redraw.pkl"); s3,z3=ld("round3/judge1_redraw.pkl")
print("sheet redraw keys",len(s2),len(s3)); D={}
for k in s2:
    if k in s3: D.setdefault(k[0],[]).append(sum(any(v==v and not math.isclose(v,y.get(t,9e9),rel_tol=1e-9,abs_tol=1e-12) for t,v in x.items()) for x,y in zip(s2[k],s3[k])))
print("redraw texts that differ:",{k:sum(v) for k,v in D.items()})
print("zero points of redraws same:",all(math.isclose(v,z3[k][j].get(t,9e9),rel_tol=1e-9,abs_tol=1e-12) or v!=v for k in z2 for j in (0,1) for t,v in z2[k][j].items()))
d2,d3=ld("round2/judge2_main.pkl"),ld("round3/judge2_main.pkl")
print("detective: old rows copied unchanged:",all(d2[k]["plain"]==d3[k]["plain"] for k in d2 if k in d3 and k[0]!="REAL"),"real rows",[d2["REAL",r]["plain"]==d3["REAL",r]["plain"] for r in ("A1","A2","B1","B2")])
