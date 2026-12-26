import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open("reduced/pt.py",encoding="utf8").read().split("# --- 3 order")[0])
# a) is deleting special? delete each sign from ordinary lines' and first lines' words
known=defaultdict(set)
for a,n,i,t,l in Vo:
    if not t:
        for w in l: known["".join(w)].add(a)
ok=lambda w,a:len(known.get(w,set())-{a})>0
print("word still known after deleting this sign (first lines, not first word | other lines):")
for c in "pftkCSdlroqTK":
    r=[]
    for top in(True,False): X=[(a,w) for a,n,i,t,l in Vo if t==top for k,w in enumerate(l) if k>0 and w.count(c)==1]; r.append(np.mean([ok("".join(x for x in w if x!=c),a) for a,w in X]))
    print(" ",UP(c),"%.0f%% %.0f%%"%(100*r[0],100*r[1]),end=";")
print()
# b) what stands after p, f, t, k
for c in "pftk":
    q=Counter(UP(w[i+1]) if i+1<len(w) else "end" for _,_,_,t,l in Vo if t for w in l for i,x in enumerate(w) if x==c); N=sum(q.values()); b=Counter(UP(w[i-1]) if i else "start" for _,_,_,t,l in Vo if t for w in l for i,x in enumerate(w) if x==c)
    print(c,N,"after:"," ".join(f"{k} {100*v/N:.0f}" for k,v in q.most_common(7)),"| before:"," ".join(f"{k} {100*v/N:.0f}" for k,v in b.most_common(6)))
# c) rewrite p and f as strings, mixtures; how much first-line difference is left
def prs2(ws): 
    c=Counter()
    for w in ws: z=["^"]+list(w)+["$"]; c.update(zip(z,z[1:]))
    return c
def left(fn,sel=lambda n:True):
    X=[(t,fn(w)) for a,n,i,t,l in Vo if sel(n) for k,w in enumerate(l) if 0<k<len(l)-1]; X=[(t,w) for t,w in X if w]; lab=np.array([t for t,_ in X]); g=lambda q:js(prs2([w for (_,w),z in zip(X,q) if z]),prs2([w for (_,w),z in zip(X,q) if not z])); return g(lab)-np.mean([g(rn.permutation(lab)) for _ in range(5)])
u=left(lambda w:w); B=dict(P="T",F="K"); S=lambda **m:(lambda w:"".join({**B,**m}.get(c,c) for c in w)); M={}
for a in ["","t","k","te","ke","Ct","Ck","tC","kC","ot","ok","l","d","o","e","C","kS","tS","tee","kee","lk","ko","to","ka","ta","ky","dy "]:
    M["p,f="+(a or "nothing")]=S(p=a,f=a)
rr=random.Random(5)
for nm,z in(("half t/k, half nothing",("t","k","","")),("t,k,nothing",("t","k","")),("te,ke,t,k",("te","ke","t","k")),("te,ke,nothing",("te","ke","")),("te,ke",("te","ke"))): M["mix "+nm]=(lambda z:lambda w:"".join(rr.choice(z) if c in "pf" else B.get(c,c) for c in w))(z)
R_=sorted((100*left(f)/u,k) for k,f in M.items()); print("left:"," | ".join(f"{k} {v:.0f}%" for v,k in R_))
print("words without p/f only: %.0f%%"%(100*left(lambda w:"" if set(w)&set("pfPF") else w)/u))
def smart(w):   # p,f become t/k before ch.. as is, te/ke before o,a,y,d and the end
    o=""
    for i,c in enumerate(w):
        if c in "pf": q=rr.choice("tk"); o+=q+("e" if i+1<len(w) and w[i+1] in "ody" else "")
        else: o+=B.get(c,c)
    return o
print("te/ke only before o,d,y: %.0f%%"%(100*left(smart)/u))
