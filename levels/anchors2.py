import sys; sys.argv=["x"]; exec(open("levels/anchors.py",encoding="utf8").read().split('print("shared words')[0]); from collections import defaultdict
def edge(P,f,l): # swap words inside a page only with words having the same first f and last l signs
    o=[]
    for p in P:
        g=defaultdict(list); q=list(p)
        for i,w in enumerate(p): g[(w[:f],w[-l:])].append(i)
        for ix in g.values():
            for i,j in zip(ix,rng.permutation(ix)): q[i]=p[j]
        o.append(q)
    return o
def edgeall(P,f,l): # same, over the whole book
    w=[x for p in P for x in p]; r=edge([w],f,l)[0]; o=[];i=0
    for p in P: o.append(r[i:i+len(p)]); i+=len(p)
    return o
v1,v23=voy("1"),voy("23"); a,b=book(J[0][1],NA),book(J[0][2],NB)
show("Voynich A / B",v1,v23)
for f,l in((1,1),(2,1),(2,2)): show(f"  same first {f} and last {l} signs, in page",edge(v1,f,l),edge(v23,f,l)); show(f"  same first {f} and last {l} signs, whole book",edgeall(v1,f,l),edgeall(v23,f,l))
show("Latin herbal / medicine",a,b); show("  same first 1 and last 1, whole book",edgeall(a,1,1),edgeall(b,1,1))
# a spelling-only guess for hidden words is not allowed in the map test: say how often the map's wrong answers look alike
def nice(w): return w.replace("C","ch").replace("S","sh").replace("K","ckh").replace("T","cth").replace("P","cph").replace("F","cfh")
fa,fb=[Counter(w for p in P for w in p) for P in(v1,v23)]; na,nb=sum(fa.values()),sum(fb.values())
sh=sorted([w for w in fa if fa[w]>=8 and fb[w]>=8],key=lambda w:-min(fa[w]/na,fb[w]/nb))[:80]
lean=lambda w:np.log2((1000*fb[w]/nb+.3)/(1000*fa[w]/na+.3)); ta=[w for w in fa if fa[w]>=15 and lean(w)<-1]; tb=[w for w in fb if fb[w]>=30 and lean(w)>1]
S=counts(v1,ta,sh)@counts(v23,tb,sh).T; S0=[counts(edgeall(v1,1,1),ta,sh)@counts(edgeall(v23,1,1),tb,sh).T for _ in range(10)]
print("\nA-type words, nearest B-type words; * = each is the other's first choice; shuffled top score",round(np.mean([s.max(1).mean() for s in S0]),2),"real",round(S.max(1).mean(),2),"B words",len(tb))
for i in sorted(range(len(ta)),key=lambda i:-fa[ta[i]])[:22]:
    o=np.argsort(-S[i])[:4]; print(f"{nice(ta[i]):9s}{fa[ta[i]]:4d} -> "+", ".join(nice(tb[j])+("*" if S[:,j].argmax()==i and j==o[0] else "")+f" {S[i,j]:.2f}" for j in o))
# stability: same nearest B word from two halves of the pages
s1=(counts(v1[::2],ta,sh)@counts(v23[::2],tb,sh).T).argmax(1); s2=(counts(v1[1::2],ta,sh)@counts(v23[1::2],tb,sh).T).argmax(1); print("same first choice from two separate halves:",(s1==s2).sum(),"of",len(ta),"luck about",round(len(ta)/len(tb),1))
