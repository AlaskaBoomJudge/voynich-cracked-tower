"""Which pairing of tall signs merges best? Held-out cost of spelling each word (sign chain of 2 back, given the word's place) plus nothing else; merges scored as: bits saved per word when the lost choice is put back at its average price by line kind."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open("reduced/draft.py",encoding="utf8").read())
import math
meta=j["meta"]; sh=lambda n:(meta[n].get("Q"),meta[n].get("B")); S=sorted({str(sh(n)) for n,_ in j["PG"]}); r=random.Random(3); r.shuffle(S); fo={s:i%5 for i,s in enumerate(S)}
W=[(fo[str(sh(n))],int(t),w) for n,L in j["PG"] for l,t,_ in L for w in l]
def cost(m):
    tot=0;n=0; alls=sorted({m.get(c,c) for _,_,w in W for c in w})+["$"]; K=len(alls)
    for f in range(5):
        c2=Counter();c1=Counter();c0=Counter();d2=Counter();d1=Counter();ch=Counter();cn=Counter()
        for q,t,w in W:
            if q==f: continue
            z=["^","^"]+[m.get(c,c) for c in w]+["$"]
            for a,b,c in zip(z,z[1:],z[2:]): c2[a,b,c]+=1;d2[a,b]+=1;c1[b,c]+=1;d1[b]+=1;c0[c]+=1
            for c in w: k=m.get(c,c); ch[t,k,c]+=1;cn[t,k]+=1
        N=sum(c0.values()); nk=Counter(m.get(c,c) for c in {c for _,_,w in W for c in w})
        for q,t,w in W:
            if q!=f: continue
            n+=1; z=["^","^"]+[m.get(c,c) for c in w]+["$"]
            for a,b,c in zip(z,z[1:],z[2:]):
                p0=(c0[c]+1)/(N+K); p1=(c1[b,c]+5*p0)/(d1[b]+5); p=(c2[a,b,c]+5*p1)/(d2[a,b]+5); tot-=math.log2(p)
            for c in w:
                k=m.get(c,c)
                if nk[k]>1: tot-=math.log2((ch[t,k,c]+.5)/(cn[t,k]+.5*nk[k]))
    return tot/n
b=cost({}); print("usual %.3f bits a word; change after merging (minus = better)"%b)
for n,m in (("p=f",dict(f="p")),("t=k",dict(t="k")),("p=t",dict(p="t")),("f=k",dict(f="k")),("p=k",dict(p="k")),("p=t, f=k",dict(p="t",f="k")),("p=k, f=t",dict(p="k",f="t")),("t=k, p=f",dict(t="k",f="p")),("all four",dict(t="k",p="k",f="k")),("sh=ch",dict(S="C")),("cth=ckh",dict(T="K")),("g=m",dict(g="m")),("r=l",dict(r="l"))): print(f"  {n:10s} {cost(m)-b:+.3f}",flush=True)
rr=random.Random(8); z=[]
for _ in range(25):
    a=rr.choice([c for c in big if C[c]>800]); q=rr.choice([c for c in big if c!=a and frozenset((a,c)) not in bad and C[c]>800]); z.append((cost({a:q})-b,a+"="+q))
z.sort(); print("random pairs: middle %+.3f, best"%z[12][0]," ".join(f"{n} {v:+.3f}" for v,n in z[:4]))
