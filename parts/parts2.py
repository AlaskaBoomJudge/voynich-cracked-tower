import sys; E_=None; s=open("parts/parts.py",encoding="utf8").read().replace("if x in bt:","if x in bt and best[1][u][i]<len(bt):"); exec(s.split('nm=["beg"')[0]+s[s.index("def tabs"):s.index('print("\\nBLIND')])
VA,VB2=sty("A"),sty("B"); pg=lambda s,o:[w for i,(nn,L) in enumerate([q for q in PG if (meta.get(q[0]) or {}).get("L")==s]) if i%2==o for l in L for w in l[0]]
def add(k,w): P[k]=(lambda e:[e[x] for x in w])(E_ if E_ else edges(w)); Q[k]=tabs(P[k])
E_=edges(VA+VB2)
for k,w in(("A",VA[:M]),("B",VB2[:M]),("B even pages",pg("B",0)[:M]),("B odd pages",pg("B",1)[:M]),("A even",pg("A",0)),("A odd",pg("A",1))): add(k,w)
lat=T["Latin medicine"]; E_=edges(lat+T["Latin herbal"]); add("L1",lat); add("L2",T["Latin herbal"]); E_=edges(lat+T["Latin stars"]); add("L3",lat); add("L4",T["Latin stars"])
E_=edges(T["Castilian"]+T["Castilian stones"]); add("C1",T["Castilian"]); add("C2",T["Castilian stones"])
ch=T["Fake: letter chain"]; T2=chain(VB2); T3=chain(VA); E_=edges(ch+T2+T3); add("F1",ch); add("F2",T2); add("FA",T3)
print("cut shared by both texts; pieces paired right by wiring alone")
for a,b,n in(("L1","L2","Latin medicine / herbal"),("L3","L4","Latin medicine / stars"),("C1","C2","Castilian medicine / stones"),("B even pages","B odd pages","Voynich B / B, alternate pages"),("A even","A odd","Voynich A / A, alternate pages (half size)"),("A","B","Voynich A / Voynich B"),("F1","F2","letter chain of B / another of B"),("FA","F1","letter chain of A / letter chain of B")):
    s,ok,m,X=match(a,b); per=[sum(Q[b][0][u][X[u][i]]==x for i,x in enumerate(Q[a][0][u]) if x in Q[b][0][u] and X[u][i]<len(Q[b][0][u])) for u in range(3)]; print(f"{n:44s} fit {s:.2f} right {ok} of {m} ({100*ok/m:.0f}%)  beginnings {per[0]}, middles {per[1]}, endings {per[2]}",flush=True)
print("self-copying onto Latin medicine, stars, Italian, German:",[round(match("Fake: self-copying",g,40)[0],2) for g in("Latin medicine","Latin stars","Italian","German")])
