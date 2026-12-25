import sys; sys.path.insert(0,"undo/attack")
from lib import *
A=load("ZL")
def words(f): return re.findall(r"[^\W\d_]+",open("data/raw/medieval_books/"+f,encoding="utf8",errors="replace").read().lower())
def wrap(src,how):
    i=0;o=[]; W=sum(len("".join(l["w"])) for l in A)/sum(len(l["w"]) for l in A); m=np.mean([len(w) for w in src[:30000]])
    for l in A:
        if how=="count": q=src[i:i+len(l["w"])]
        else:
            cap=(len("".join(l["w"]))+len(l["w"]))*(m+1)/(W+1); q=[];t=0
            while i+len(q)<len(src) and (not q or t+len(src[i+len(q)])<=cap): t+=len(src[i+len(q)])+1; q.append(src[i+len(q)])
        i+=len(q); 
        if q: o.append(dict(l,w=q,gap=[]))
    return o
def plant(R,D,sh,seed):
    g=np.random.default_rng(seed); return [dict(r,w=D[g.integers(len(D))]+r["w"]) if r["z"]=="F" and g.random()<sh else r for r in R]
def learned(R,z="F",reps=6):
    """the recipe of edges.py part 3, drop only: a first sign is flagged on half the sheets if 1.3x as common as inside and dropping it raises the average log count; judged on the other half"""
    sh=sorted({r["s"] for r in R},key=str); o=[];fx=Counter()
    for k in range(reps):
        p=np.random.default_rng(k).permutation(len(sh)); a={sh[i] for i in p[:len(sh)//2]}; I=Counter(r["w"] for r in R if r["z"]=="I" and r["s"] in a); n=sum(I.values()); ic=Counter(w[0] for w in I.elements()); X=[r["w"] for r in R if r["z"]==z and r["s"] in a]; xc=Counter(w[0] for w in X); D=set()
        for c,v in xc.items():
            if v>=8 and v/len(X)/((ic[c]+1)/n)>=1.3 and np.mean([np.log(I[w[1:]]+.1)-np.log(I[w]+.1) for w in X if w[0]==c])>0: D.add(c)
        fx.update(D); Y=[r["w"] for r in R if r["z"]==z and r["s"] not in a]; t=[w for w in Y if w[0] in D]; C=defaultdict(list); [C[r["w"][0]].append(r["w"]) for r in R if r["z"]=="I" and r["s"] not in a and r["w"][0] in D]
        if not t: o.append((0,0,0,0,0)); continue
        mt=Counter(w[0] for w in t); f=lambda g:sum(v*np.mean([g(w) for w in C[c]]) for c,v in mt.items() if C[c])/max(1,sum(v for c,v in mt.items() if C[c])); o.append((len(t)/len(Y),np.mean([w in I for w in t]),np.mean([w[1:] in I for w in t]),f(lambda w:w in I),f(lambda w:w[1:] in I)))
    v=100*np.mean(o,0); return f"touched {v[0]:4.1f}%: {v[1]:3.0f}->{v[2]:3.0f}%, control {v[3]:3.0f}->{v[4]:3.0f}%  signs "+" ".join(f"{c}({n})" for c,n in fx.most_common(8)),fx
def rep(t,R):
    s,fx=learned(R); L=Look(R); D={c for c,n in fx.items() if n>=4}; print(f"{t:44s} {s}")
    F=[r for r in R if r["z"]=="F"]; I=[r for r in R if r["z"]=="I"]
    print("     profile against inside, luck off:"," ".join(f"{n} {np.mean([exc([f(r['w']) for r in F if r['H']==H],[f(r['w']) for r in I if r['H']==H]) for H in '123']):.1f}" for n,f in(("first",lambda w:w[0]),("second",lambda w:w[1]),("last",lambda w:w[-1]),("length",lambda w:min(len(w),9)))))
    if D: 
        q=[r for r in F if r["w"][0] in D],[r for r in I if r["w"][0] in D]; show("   unknown, sign+length",gap(*q,L,drop)); show("   unknown, sign+next sign",gap(*q,L,drop,"sign+next sign")); o,S,a=compare(R,D); print("     bits:"," | ".join(f"{k} {v:+.2f}" for k,v in o.items()),f"share {100*a:.0f}%")
rep("VOYNICH ZL",recs(A)); rep("VOYNICH IT2a",recs(load("IT")))
for f in("latin_herbarium_egerton747.txt","latin_platearius_practica.txt","castilian_sevillana_medicina.txt","italianmed_libro_dei_colori_sec15.txt"):
    s=words(f)
    for how in("count","width"): R=recs(wrap(s,how)); rep(f[:28]+" "+how,R)
    for sh in(.1,.4): rep(f[:28]+f" PLANTED {sh:.0%}",plant(R,"dst",sh,3))
