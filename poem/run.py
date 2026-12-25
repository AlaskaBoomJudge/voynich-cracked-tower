"""User's idea (2026-12-24): is the text a poem? Quick look, no rules fixed beforehand. Practised on real verse.
ratio = seen / expected after shuffling (line ends within the page; words within the line)."""
import re,random,sys,os
import numpy as np
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","data/raw/")
def voy(f,hands):
    P=[];h=None;t=open(R+f,encoding="utf8",errors="replace").read()
    for l in t.split("\n"):
        if m:=re.match(r"<(f\w+)>\s*<!(.*)>",l): h=(re.search(r"\$H=(\S)",m[2]) or [0,"0"])[1]; P.append([]); continue
        m=re.match(r"<f\w+\.\w+,(.)P(.)>\s*(.*)",l)
        if m and h in hands:
            s=m[3]; end="<$>" in s; beg="<%>" in s; s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s); s=re.sub(r"<->",".",s); s=re.sub(r"<[^>]*>|[{}']","",s)
            w=[x for x in re.split(r"[.,\s]+",s) if x and "?" not in x and "@" not in x]
            for a,b in(("ch","C"),("sh","S")): w=[x.replace(a,b) for x in w]
            if len(w)>1: P[-1].append((w,beg,end,"<->" in m[3]))
    return [p for p in P if len(p)>4]
def book(f,verse=True,wrap=None,n=30):
    L=[re.findall(r"[^\W\d_]+",l.lower()) for l in open(R+f,encoding="utf8")]; L=[l for l in L if len(l)>1]
    if wrap:
        w=[x for l in L for x in l]; L=[];c=[]
        for x in w:
            if sum(map(len,c))+len(c)+len(x)>wrap: L.append(c);c=[]
            c.append(x)
    return [[(l,0,0,0) for l in L[i:i+n]] for i in range(0,len(L)-n,n)]
def test(P,K=200,seed=1):
    r=random.Random(seed); o=[]
    e=lambda w,k:w[-k:]
    for k in(2,3):
        ends=[[e(l[0][-1],k) for l in p] for p in P]
        def sc(E): return np.array([sum(a==b for x in E for a,b in zip(x,x[d:])) for d in(1,2,3)],float)
        t=sc(ends); N=np.array([sc([r.sample(x,len(x)) for x in ends]) for _ in range(K)]); o+=[(t/N.mean(0)),(t-N.mean(0))/N.std(0)]
    W=[l[0] for p in P for l in p]
    f=lambda W:np.array([sum(a[-2:]==b[-2:] and a!=b for w in W for a,b in zip(w,w[1:])),sum(a[0]==b[0] and a!=b for w in W for a,b in zip(w,w[1:]))],float)
    N=np.array([f([r.sample(w,len(w)) for w in W]) for _ in range(40)]); o.append(f(W)/N.mean(0))
    return o
def length(P):
    a=[np.array([sum(map(len,l[0])) for l in p if not l[2] and not l[3]]) for p in P]; a=[x/x.mean() for x in a if len(x)>4]; fin=[sum(map(len,l[0]))/np.median([sum(map(len,q[0])) for q in p if not q[2]] or [1]) for p in P for l in p if l[2]]
    return np.concatenate(a).std() if a else float("nan"),(np.median(fin) if fin else float("nan"))
if __name__=="__main__":
    M="medieval_books/"
    X=[("Turkish hymns, rhymed (verse)",book("old_turkish/turkish_yunus_emre_ilahiler.txt")),("Latin herbal poem, Macer (verse)",book(M+"latin_macer_floridus.txt")),("Latin medical poem, Aegidius (verse)",book(M+"latin_aegidius_corboliensis_medicaminum.txt")),
    ("Macer re-wrapped as prose",book(M+"latin_macer_floridus.txt",wrap=45)),("Latin herbal, prose",book(M+"latin_platearius_practica.txt",wrap=55)),("Italian baths, prose",book(M+"italianmed_bagni_di_pozzuoli_trattato_napoletano_sec15.txt",wrap=55))]
    for s in "123": X.append((f"Voynich ZL scribe {s}",voy("zl/ZL3b-n.txt",s)))
    print(f"{'':38s} lines | same last 2 signs, lines 1/2/3 apart (z)      | last 3 signs (z)                   | neighbours: same ending, same start | line length spread, last line of paragraph")
    q=lambda a,z:" ".join(f"{x:.2f}({y:+.1f})" for x,y in zip(a,z))
    for n,P in X:
        o=test(P); s,f=length(P); print(f"{n:38s} {sum(map(len,P)):5d} | {q(o[0],o[1]):45s} | {q(o[2],o[3]):40s} | {o[4][0]:.2f} {o[4][1]:.2f} | {s:.2f} {f:.2f}",flush=True)
