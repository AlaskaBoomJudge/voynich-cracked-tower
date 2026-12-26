"""(c) which tests differ between round two and three, program by program, and by how much in error widths"""
import pickle,math,numpy as np; from pathlib import Path; from collections import defaultdict
B=Path(__file__).resolve().parents[2]; ld=lambda p:pickle.load(open(B/p,"rb"))
r2,m2=ld("round2/judge1_main.pkl"); r3,m3=ld("round3/judge1_main.pkl")
T=defaultdict(lambda:defaultdict(lambda:[0,0.]))
for k in m2:
    if k not in m3 or k[0]=="REAL": continue
    for x,y in zip(m2[k],m3[k]):
        for t,v in x.items():
            w=y.get(t,float("nan"))
            if v==v and not math.isclose(v,w,rel_tol=1e-9,abs_tol=1e-12):
                e=r2[k[1]][t][1] if t in r2[k[1]] else float("nan"); a=T[k[0]][t]; a[0]+=1; a[1]=max(a[1],abs(v-w)/e if e==e else 0)
for i in T:
    q=T[i]; big={t:(n,round(z,2)) for t,(n,z) in q.items() if z>1e-6}; print(i,"tests that differ",len(q),"| shift above a millionth of an error width:",len(big),"by list",{l:sum(t[0]==l for t in big) for l in {t[0] for t in big}}, "" if len(big)>12 else big)
_,z2=ld("round2/judge1_redraw.pkl"); _,z3=ld("round3/judge1_redraw.pkl")
print("zero points",{(k[0],j,t):(v,z3[k][j].get(t)) for k in z2 for j in (0,1) for t,v in z2[k][j].items() if v==v and not math.isclose(v,z3[k][j].get(t,9e9),rel_tol=1e-9,abs_tol=1e-12)})
