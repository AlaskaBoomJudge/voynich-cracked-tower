"""Claims 1 to 4 as worded, own count: known-word share, sign-pair difference left, what follows p. Rewrites ranked among all rivals, chosen on half the sheets, judged on the other half."""
import sys; sys.path.insert(0,"reduced/attack")
from rivals import *
def js(a,b):
    K=list(set(a)|set(b)); p=np.array([a[k] for k in K],float); q=np.array([b[k] for k in K],float); p/=p.sum(); q/=q.sum(); h=lambda x:-(x[x>0]*np.log2(x[x>0])).sum(); return h((p+q)/2)-(h(p)+h(q))/2
def prs(ws):
    c=Counter()
    for w in ws: z=["^",*w,"$"]; c.update(zip(z,z[1:]))
    return c
def rew(W,zB,zA):
    def f(u):
        u=u.replace("8","K")
        if u.count("9")!=1: return u.replace("9","k")
        for z,p in((zB,"B"),(zA,"A")):
            q=W.parse(u,p)
            if q: i,c,r=q; return ("" if z[:1]=="<" and c[0] in("^","^o","qo") else u[:i])+(W.zz(z,c[1]) if p=="B" else z.replace("<",""))+r
    return f
for src in("ZL","IT"):
    P=pages(src); W=World(P,ns=300); kn=defaultdict(set); [kn[w].add(g["s"]) for g in P for w in g["L"]]; ok=lambda w,s:len(kn.get(w,set())-{s})>0
    print("\n####",src); aft=Counter(); n=0
    for st in("all","1A","2B","3B"):
        o=[]
        for c in "9tk":
            q=Counter(SHOW.get(w[i+1],w[i+1]) if i+1<len(w) else "end" for g in P if st in("all",g["st"]) for w in g["T"] for i,x in enumerate(w) if x==c); t=sum(q.values()); o.append(f"{SHOW.get(c,c)} (n {t}): ch/sh {100*(q['ch']+q['sh'])/t:.0f}%, e {100*q['e']/t:.1f}%")
        print("  after the sign, first-line inner words,",st,":"," | ".join(o))
    Bc,Ac=cands(W); U_=[(gi,u) for gi,l in enumerate(W.p) for u in l]
    def share(part,z,sel=None): 
        f=rew(W,z,z); v=[(gi,ok(f(u),P[gi]["s"])) for gi,u in U_ if W.parse(u,part)]; a=np.zeros((len(P),2)); [a.__setitem__(gi,a[gi]+(1,x)) for gi,x in v]; return a
    simple=[(c,share("A",c)+share("B",c+"~")) for c in dict.fromkeys(["",*signs(W)])]; simple.sort(key=lambda x:-x[1][:,1].sum()/x[1][:,0].sum()); print("  CLAIM 1, 2. p (all) put back as:"," ".join(f"{sh(c) or 'nothing'} {100*a[:,1].sum()/a[:,0].sum():.0f}%" for c,a in simple[:7]))
    d=dict(simple); 
    for x,y in(("k",""),("k","t"),("t","")): b=W.boot(np.c_[d[x][:,1]-d[y][:,1],d[x][:,0]]); r=100*b[:,0]/b[:,1]; print(f"     {x or 'nothing'} minus {y or 'nothing'}: {100*(d[x][:,1]-d[y][:,1]).sum()/d[x][:,0].sum():+.1f} points [{np.quantile(r,.025):+.1f},{np.quantile(r,.975):+.1f}]")
    print("     real words on first lines known:"," ".join(f"{c} {100*np.mean([ok(w,P[g]['s']) for g,l in enumerate(W.T) for w in l if w.count(c)==1]):.0f}%" for c in "tk"))
    X=[(1,w) for g in P for w in g["T"]]+[(0,w) for g in P for w in g["L"]]; X=[(t,w) for t,w in X if w.strip("89")]; lab=np.array([t for t,_ in X]); 
    def left_(f,only=False,use=None):
        Q=[(f(w) or "o") if set(w)&set("98") else w for _,w in X]; k=np.array([not(only and set(w)&set("98")) for _,w in X]); g=lambda l:js(prs([q for q,a,z in zip(Q,l,k) if a and z]),prs([q for q,a,z in zip(Q,l,k) if not a and z])); r=np.random.default_rng(1); return g(lab)-np.mean([g(r.permutation(lab)) for _ in range(4)])
    u=left_(lambda w:w); print("  CLAIM 4. sign-pair difference left; share of p+ch words known. Words without p, f only: %.0f%%"%(100*left_(lambda w:w,True)/u)); rows=[]
    for z in Bc:
        if z in("","<"): continue
        a=share("B",z); rows.append((100*left_(rew(W,z,"k"))/u,100*a[:,1].sum()/a[:,0].sum(),z,a))
    rows.sort(key=lambda r:r[0]); print("     p+other put back as k throughout. Smallest difference:"," | ".join(f"{nm(z,'B')} {l:.0f}%, known {s:.0f}%" for l,s,z,_ in rows[:12])); print("     most known:"," | ".join(f"{nm(z,'B')} {s:.0f}%, left {l:.0f}%" for l,s,z,_ in sorted(rows,key=lambda r:-r[1])[:8]),flush=True)
    win=Counter(); rg=np.random.default_rng(2); J=[]
    for _ in range(200):
        h=np.isin(W.psheet,rg.permutation(len(W.sheets))[:len(W.sheets)//2]); sc=lambda a,m:a[m,1].sum()/a[m,0].sum(); r=max(rows,key=lambda r:sc(r[3],h)); win[nm(r[2],"B")]+=1; J.append(100*sc(r[3],~h))
    print("     chosen on half by known share:",dict(win),"judged on the other half %.0f%%"%np.mean(J))
