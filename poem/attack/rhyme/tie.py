"""Does 'tie stops at the line end' support verse? tie = % of next first sign settled by last sign, minus luck."""
import sys,os; sys.path.insert(0,os.getcwd())
from practice import *
rg=np.random.default_rng(3)
def share(p,K=100):
    a,na=codes([x for x,_ in p]); b,nb=codes([y for _,y in p]); c=np.bincount(b)/len(b); H=-(c*np.log2(c)).sum(); N=[mi(a,na,rg.permutation(b),nb) for _ in range(K)]; return 100*(mi(a,na,b,nb)-np.mean(N))/H,100*np.std(N)/H
def matched(p,n,R=60): # same number of pairs, middle 95%
    v=[share([p[i] for i in rg.choice(len(p),n,replace=False)],15)[0] for _ in range(R)]; return np.percentile(v,[2.5,97.5])
def js(a,b):
    ka=Counter(a);kb=Counter(b);s=0
    for x in set(ka)|set(kb):
        p,q=ka[x]/len(a),kb[x]/len(b);m=(p+q)/2
        s+=.5*(p*np.log2(p/m) if p else 0)+.5*(q*np.log2(q/m) if q else 0)
    return s
D=R+"old_turkish/"
T=[("verse Vergil",UN["Vergil"]),("verse Ovid",UN["Ovid"]),("verse Macer",UN["Macer"]),("verse Aegidius",UN["Aegidius"]),("verse Archpoet",RH["Archpoet songs (rhymed)"]),("verse hymns",RH["hymns (rhymed)"]),("verse Yunus",RH["Yunus Emre (rhymed)"])]
w3=[("prose Platearius",M+"latin_platearius_practica.txt"),("prose Trotula",M+"latin_trotula.txt"),("prose Aldobrandino",M+"italianmed_aldobrandino_libro_cura_malattie.txt"),("prose Colori",M+"italianmed_libro_dei_colori_sec15.txt"),("prose Macer Castil.",M+"castilian_macer_herbolario_ms.txt"),("prose cookbook",M+"italianmed_libro_di_cucina_sec14_frati_casanatense.txt")]
T+=[(n,book(f,wrap=45)) for n,f in w3]+[("Voynich "+h,voy("zl/ZL3b-n.txt",h)) for h in "123"]
print("text | tie inside, over line end (sd of luck) | 95% range of inside tie at the over-end sample size | line-first signs differ from mid-line, line-last signs differ (bits x1000, luck removed) | letters-per-line spread")
for n,P in T:
    I=[(a[-1],b[0]) for p in P for l in p for a,b in zip(l[0],l[0][1:])]; E=[(a[0][-1][-1],b[0][0][0]) for p in P for a,b in zip(p,p[1:]) if not a[2]]
    i,_=share(I);e,s=share(E);lo,hi=matched(I,len(E)); 
    f=[l[0][0][0] for p in P for l in p]; fm=[x[0] for p in P for l in p for x in l[0][1:]]; g=[l[0][-1][-1] for p in P for l in p]; gm=[x[-1] for p in P for l in p for x in l[0][:-1]]
    def ex(a,b): t=js(a,b); al=a+b; o=[]; 
    def exc(a,b):
        t=js(a,b); al=np.array(a+b); o=[]
        for _ in range(10): q=rg.permutation(al); o.append(js(list(q[:len(a)]),list(q[len(a):])))
        return 1000*(t-np.mean(o))
    L=np.array([sum(map(len,l[0])) for p in P for l in p if not l[2]])
    print(f"{n:20s} | {i:4.1f} {e:5.1f} ({s:.1f}; {len(E)}) | {lo:4.1f}-{hi:4.1f} | {exc(f,fm):6.1f} {exc(g,gm):6.1f} | {L.std()/L.mean():.2f}",flush=True)
# drawing gaps: same written line, words on both sides of a drawing
print("\nTie over a drawing gap inside a line, against ordinary neighbours in the same lines")
for f in("zl/ZL3b-n.txt","../../replication/IT2a-n.txt"):
  for hs in("1","2","3","123"):
    h=None;G=[];O=[];fg=[];fo=[]
    for l in open(R+f,encoding="utf8",errors="replace"):
        l=l.rstrip("\n")
        if m:=re.match(r"<(f\w+)>\s*<!(.*)>",l): h=(re.search(r"\$H=(\S)",m[2]) or [0,"0"])[1]; continue
        m=re.match(r"<f\w+\.\w+,(.)P(.)>\s*(.*)",l)
        if not(m and h in hs and "<->" in m[3]): continue
        s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",m[3]); s=s.replace("<->",".|."); s=re.sub(r"<[^>]*>|[{}']","",s); w=[x.replace("ch","C").replace("sh","S") for x in re.split(r"[.,\s]+",s) if x]
        for i in range(len(w)-1):
            if w[i]=="|" : continue
            if w[i+1]=="|":
                if i+2<len(w) and not any(c in w[i]+w[i+2] for c in "?@|"): G.append((w[i][-1],w[i+2][0]))
            elif not any(c in w[i]+w[i+1] for c in "?@"): O.append((w[i][-1],w[i+1][0]))
    a,sa=share(G); b,_=share(O); lo,hi=matched(O,min(len(G),len(O)-1)); print(f[-10:],"scribe",hs,f"over gap {a:.1f} (luck sd {sa:.1f}, {len(G)} pairs) | ordinary {b:.1f} ({len(O)}), at gap sample size {lo:.1f}-{hi:.1f}",flush=True)
print("\nPoems wrapped into Voynich line lengths (verse line not = written line): over written line ends")
from importlib import import_module
sys.path.insert(0,"attack/rhyme"); inn=import_module("inner")
for n,P in T[:7]:
    L=inn.poured(inn.ws(P),inn.SH); E=[(a[-1][-1],b[0][0]) for a,b in zip(L,L[1:])]; e,s=share(E); print(f"{n:20s} {e:.1f} (luck sd {s:.1f}, {len(E)})")
print("\nHexameters and rhymed poems in cipher, beat test (inner2), 10,000 words or all")
for n,P in T[:7]:
    w=inn.ws(P)[:10000]; o=[]
    for name,fn in(("k2",2),("k3",3),("merge5",0),("verbose",-1)):
        z=[]
        for s in range(3):
            r=np.random.default_rng(s); al=sorted(set("".join(w)))
            if fn>0: x=["".join(chr(0x4e00+(ord(c)%2000)*10+int(r.integers(fn))) for c in q) for q in w]
            elif fn==0: mp={c:chr(97+int(r.integers(5))) for c in al}; x=["".join(mp[c] for c in q) for q in w]
            else: mp={c:"".join(chr(97+int(v)) for v in r.integers(0,15,int(r.integers(1,4)))) for c in al}; x=["".join(mp[c] for c in q) for q in w]
            z.append(inn.inner2(inn.poured(x,inn.SH),80,s)[0])
        o.append(name+" "+"/".join("%.1f"%a for a in z))
    print(f"{n:20s}"," | ".join(o),flush=True)
