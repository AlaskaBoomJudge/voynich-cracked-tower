"""line ends. last sign/ending at line end v inner words; whole common words that avoid or seek the line end"""
import random, collections
from base import *
rng=random.Random(8)
def rate(rows,f):  # rows=(page,words)
    e=[w for _,l in rows for w in l[-1:] if w]; m=[w for _,l in rows for w in l[1:-1] if w]
    return 100*sum(map(f,m))/len(m),100*sum(map(f,e))/len(e),len(m),len(e)
def tv(rows,key):
    e,m=collections.Counter(),collections.Counter()
    for _,l in rows:
        if len(l)<4: continue
        if l[-1]: e[key(l[-1])]+=1
        for w in l[1:-1]:
            if w: m[key(w)]+=1
    a,b=sum(e.values()),sum(m.values()); return sum(abs(e[k]/a-m[k]/b) for k in set(e)|set(m))/2
def shuf(rows): return [(p,l[:1]+rng.sample(l[1:],len(l)-1)) for p,l in rows]
def common(rows,top=30,R=200):
    """top common words: line-end count v expected under shuffle of words 2..n in the line; share with |z|>3"""
    C=collections.Counter(w for _,l in rows for w in l[1:] if w); W=[w for w,_ in C.most_common(top)]
    E={w:0. for w in W}; V={w:0. for w in W}; O=collections.Counter(l[-1] for _,l in rows if len(l)>2)
    for _,l in rows:
        if len(l)<3: continue
        c=collections.Counter(l[1:]); 
        for w in c:
            if w in E: p=c[w]/(len(l)-1); E[w]+=p; V[w]+=p*(1-p)
    return [(w,O[w],E[w],(O[w]-E[w])/max(V[w],1e-9)**.5) for w in W]
def show(nm,rows):
    k1=lambda w:w[-1]; o=tv(rows,k1); s=[tv(shuf(rows),k1) for _ in range(30)]
    c=common(rows); av=[x for x in c if x[3]<-3]; sk=[x for x in c if x[3]>3]
    chi=sum(x[3]**2 for x in c)/len(c)
    pages=sorted({p for p,_ in rows}); by=collections.defaultdict(list)
    for r in rows: by[r[0]].append(r)
    b=sorted(tv([r for p in (rng.choice(pages) for _ in pages) for r in by[p]],k1) for _ in range(200))
    print(f"{nm:26s} lines {len(rows):5d} last-sign shift {o:.3f} [{b[5]:.3f},{b[194]:.3f}] shuffled {sum(s)/30:.3f} | 30 commonest words mean z2 {chi:5.1f} avoid {len(av)} seek {len(sk)}: "+", ".join(f"{w} {o}/{e:.0f}" for w,o,e,z in sorted(av,key=lambda x:x[3])[:6])+" || "+", ".join(f"{w} {o}/{e:.0f}" for w,o,e,z in sorted(sk,key=lambda x:-x[3])[:5]),flush=True)
En={"-am":lambda w:w.endswith("am"),"-m":lambda w:w[-1]=="m","-ain":lambda w:w.endswith("ain"),"-y":lambda w:re.search(r"(?<![edh])y$",w) is not None,"-any y":lambda w:w[-1]=="y","-eey":lambda w:w.endswith("eey")}
for n in VF:
    P=[l for l in paras(n)]
    for nm,kw in (("lang B",dict(L="B")),("lang A",dict(L="A"))):
        r=[(l["page"],flat(l)) for l in P if all(l.get(a)==b for a,b in kw.items()) and len(flat(l))>2]
        print(n,nm,{k:tuple(round(x,1) for x in rate(r,f)) for k,f in En.items()})
    lb=[w for l in ivtff(n) if l["K"]=="L" and l.get("L")=="B" and len(flat(l))==1 for w in flat(l) if w]
    print(n,"B one-word labels",len(lb),{k:round(100*sum(map(f,lb))/len(lb),1) for k,f in En.items()})
    for nm,kw in (("hand 1",dict(H="1")),("hand 2",dict(H="2")),("hand 3",dict(H="3"))):
        L=[l for l in P if all(l.get(a)==b for a,b in kw.items())]
        show(f"{n} {nm}",[(l["page"],flat(l)) for l in L if len(flat(l))>2])
        show(f"{n} {nm} no par. ends",[(l["page"],flat(l)) for l in L if len(flat(l))>2 and not l["last"]])
for wr in (True,False):
    C=corema(wr)
    for m,v in C.items():
        r=[x for x in v if len(x[1])>2]
        if len(r)>600: show(f"recipes {m} {'written' if wr else 'expanded'}",r)
for k,v in gens().items(): show(k,[(i//25,l) for i,l in enumerate(v[:1300]) if len(l)>2])
sys.path.insert(0,R+"handmade")
import zipfile
z=zipfile.ZipFile(R+"data/raw/gibberish2022/gibberish_transcriptions.zip"); r=[]
for f in sorted(z.namelist()):
    for x in z.read(f).decode("utf-8","replace").splitlines():
        w=[c for c in map(cl,x.split()) if c]
        if len(w)>2: r.append((f,w))
show("human gibberish",r)
