"""Claims 3, 4, 5. Own counts."""
import sys; sys.path.insert(0,"human/attack_book"); from c1 import *; import zipfile,unicodedata
from collections import Counter,defaultdict
def ci(num,den,B=4000):
    n,d=np.array(num,float),np.array(den,float); i=r.integers(0,len(n),(B,len(n))); q=n[i].sum(1)/np.maximum(d[i].sum(1),1e-9); return f"{n.sum():.0f}/{d.sum():.1f} = {n.sum()/d.sum():.2f} [{np.percentile(q,2.5):.2f},{np.percentile(q,97.5):.2f}]"
def two(a,b,B=4000):
    f=lambda x,i:x[0][i].sum(1)/x[1][i].sum(1); q=[f(x,r.integers(0,len(x[0]),(B,len(x[0])))) for x in (np.array(a).T,np.array(b).T)]; return np.percentile(q[0]-q[1],[2.5,97.5]).round(2)
P,H=read()
print("CLAIM 3")
TALL={132,133,134,137,139,146,148,149,151,155,156,159,161,162,167,168,176,177,178,179,180,181,182,183,184,186,188,196,199,216,245,246,191,200,207}
W=[]
for p,L in P.items():
    if len(L)<6: continue
    for i,l in enumerate(L):
        for j,w in enumerate(l["raw"]):
            c=[int(x) for x in re.findall(r"@(\d+);",w)]; le=re.findall(r"[bjuvxz]",re.sub(r"<[^>]*>|\{[^}]*\}","",w))
            W.append(dict(p=p,pos=i/(len(L)-1),top=l["top"],first=j==0,last=j==len(l["raw"])-1,tall=any(x in TALL for x in c),plain=bool(le) or any(x not in TALL for x in c),letter=bool(le),code=bool([x for x in c if x not in TALL]),x="x" in le,le=le,g=bool(re.search("[tkpf]",w)) or any(x in TALL for x in c),pf=bool(re.search("[pf]",w)),h=H[p].get("H"),L=H[p].get("L"),I=H[p].get("I"),n=l["n"],w=w))
by=defaultdict(list); [by[x["p"]].append(x) for x in W]
def test(name,odd,where,pool=lambda x:True):
    o=[];e=[]
    for v in by.values():
        v=[x for x in v if pool(x)]; k=sum(odd(x) for x in v)
        if k: o.append(sum(odd(x) and where(x) for x in v)); e.append(k*sum(map(where,v))/len(v))
    print(f"  {name:66s}",ci(o,e) if sum(e) else "-")
O=lambda x:x["tall"] or x["plain"]; pl=lambda x:x["plain"]; ta=lambda x:x["tall"]; top=lambda x:x["top"]; nt=lambda x:not x["top"]
print("  words odd",sum(map(O,W)),"tall kind",sum(map(ta,W)),"not tall",sum(map(pl,W)))
test("all odd, top line",O,top); test("fancy tall signs, top line",ta,top); test("odd but NOT tall, top line",pl,top); test("   letters b j u v x z",lambda x:x["letter"],top); test("   numbered, not tall",lambda x:x["code"],top)
test("not tall, first word of top line",pl,lambda x:x["top"] and x["first"]); test("not tall, rest of top line",pl,lambda x:x["top"] and not x["first"])
test("all, first word of top line",O,lambda x:x["top"] and x["first"]); test("all, rest of top line",O,lambda x:x["top"] and not x["first"])
test("fancy tall, chance drawn from words with a tall sign",ta,top,lambda x:x["g"]); test("fancy tall, chance drawn from words with p or f shape or fancy",ta,top,lambda x:x["pf"] or x["tall"])
for a,b in ((0,1/3),(1/3,2/3),(2/3,1.01)): test(f"all odd, page part {a:.2f}-{b:.2f}, chance from non-top lines only",O,lambda x:a<=x["pos"]<b,nt); test(f"   not tall, same",pl,lambda x:a<=x["pos"]<b,nt)
test("not tall, last word of line, chance from non-top lines",pl,lambda x:x["last"],nt)
tot=Counter((x["I"],x["L"],x["h"]) for x in W)
for c in "xbjuvz":
    k=Counter((x["I"],x["L"],x["h"]) for x in W if c in x["le"]); print("  ",c,sum(k.values()),"words on",len({x["p"] for x in W if c in x["le"]}),"pages; section/style/scribe",dict(k),"last sign" ,sum(x["w"].endswith(c) for x in W if c in x["le"]))
for h in "12345":
    n=sum(x["h"]==h for x in W); n and print(f"   scribe {h}: not tall {1000*sum(x['plain'] for x in W if x['h']==h)/n:.1f}, fancy tall {1000*sum(x['tall'] for x in W if x['h']==h)/n:.1f} per 1000 of {n}")
print("\nCLAIM 4: next word identical, over chance (exact, words shuffled on the page)")
def pages(P,H,f): return {p:[dict(l,w=[w if not bad(w) else None for w in l["w"]]) for l in L] for p,L in P.items() if f(p,H.get(p,{}))}
z=zipfile.ZipFile("data/raw/gibberish2022/gibberish_transcriptions.zip"); V={}
for n in z.namelist():
    V[n]=[]
    for l in z.read(n).decode("utf8","replace").splitlines():
        w=[c for c in ("".join(c for c in unicodedata.normalize("NFC",x.lower()) if c.isalpha()) for x in l.split()) if c]
        if w: V[n].append(dict(w=[tuple(x) for x in w],top=False,gaps=set(),n=0))
def rep(D,inner=True,line=False,drop=0,d=1,minl=0,cap=None):
    o=[]
    for p,L in D.items():
        R=[(l["w"],l["gaps"]) for l in L if not l["top"]]; R=[([w if (not inner or 0<i<len(ws)-1) else None for i,w in enumerate(ws)],g) for ws,g in R]
        al=Counter(w for ws,_ in R for w in ws if w); dr={w for w,_ in al.most_common(drop)} if drop else set(); ob=ex=0; N=sum(al.values())
        if N<30: continue
        q=sum(v*(v-1) for w,v in al.items() if w not in dr and len(w)>=minl)/(N*(N-1))
        for ws,g in R:
            pr=[(ws[i],ws[i+d]) for i in range(len(ws)-d) if ws[i] and ws[i+d] and not any(k in g for k in range(i,i+d))]; ob+=sum(a==b and a not in dr and len(a)>=minl for a,b in pr)
            if line:
                c=Counter(w for w in ws if w and w not in dr and len(w)>=minl); m=sum(bool(w) for w in ws); ex+=len(pr)*sum(v*(v-1) for v in c.values())/(m*(m-1)) if m>1 else 0
            else: ex+=len(pr)*q
        o.append((ob,ex))
    return o
Z=lambda o:ci(*zip(*o))
B={}
for nm in ("ZL","IT","RF"):
    Q,_=read(nm)
    for n,f in SEC.items():
        D=pages(Q,H,f); a=rep(D); B[nm,n]=a; print(f"  {nm} {n:10s} {len(a)} pages {Z(a)}"+(f" | whole lines {Z(rep(D,False))} | against the same LINE shuffled {Z(rep(D,line=True))} | two apart {Z(rep(D,d=2))} | without the page's 3 commonest {Z(rep(D,drop=3))} | 3+ signs {Z(rep(D,minl=3))}" if nm=="ZL" else ""))
v=rep(V); print("  volunteers",Z(v),"| whole lines",Z(rep(V,False)),"| same line shuffled",Z(rep(V,line=True)),"| two apart",Z(rep(V,d=2)),"| without 3 commonest",Z(rep(V,drop=3)),"| 3+ letters",Z(rep(V,minl=3)))
t=sorted(((o,round(e,1)) for o,e in v),reverse=True); print("  volunteers observed, expected:",t[:8],"with none:",sum(o==0 for o,e in t),"over chance:",sum(o>e for o,e in t),"below",sum(o<e for o,e in t))
for n in SEC: print("  range of difference book - volunteers",n,two(B["ZL",n],v)," book - bathing",two(B["ZL",n],B["ZL","bathing B"]))
print("  median page length, words inside lines: volunteers",np.median([sum(max(0,len(l["w"])-2) for l in L) for L in V.values()]))
print("\nCLAIM 5: line starts like a line d above, over chance (lines shuffled on the page, top lines out)")
def alt(D,d=1,true=True,par=False,key=lambda w:w[0]):
    o=[]
    for p,L in D.items():
        seq=[(i,sum(l["top"] for l in L[:i+1]),key(l["w"][0]) if l["w"][0] else None) for i,l in enumerate(L) if not l["top"]]; seq=[x for x in seq if x[2]]
        if len(seq)<6: continue
        ix={x[0]:x for x in seq}; pr=[(x,ix[x[0]+d]) for x in seq if x[0]+d in ix and ix[x[0]+d][1]==x[1]] if true else [(a,b) for a,b in zip(seq,seq[d:])]
        ob=sum(a[2]==b[2] for a,b in pr); G=defaultdict(list); [G[x[1] if par else 0].append(x[2]) for x in seq]; ex=0
        for a,_ in pr: c=Counter(G[a[1] if par else 0]); m=sum(c.values()); ex+=sum(v*(v-1) for v in c.values())/(m*(m-1)) if m>1 else 0
        o.append((ob,ex))
    return o
for nm in ("ZL","IT","RF"):
    Q,_=read(nm)
    for n,f in {**SEC,"all A":lambda p,h:h.get("L")=="A","A not plants":lambda p,h:h.get("L")=="A" and h.get("I")!="H"}.items():
        D=pages(Q,H,f); a=alt(D); B[nm,n,5]=a; print(f"  {nm} {n:12s} same paragraph, truly next line {Z(a)}"+(f" | their way {Z(alt(D,1,False))} | shuffle inside paragraph {Z(alt(D,1,True,True))} | 2 above {Z(alt(D,2))} | 3 above {Z(alt(D,3))} | 4 above {Z(alt(D,4))} | whole first word {Z(alt(D,key=lambda w:w))}" if nm=="ZL" else ""))
v5=alt(V); print("  volunteers",Z(v5),"2 above",Z(alt(V,2)))
D=pages(P,H,SEC["plants A"])
for s0 in ("d","q","s","y","o","ch","sh","t","k","cth"):
    o=[]
    for p,L in D.items():
        q=[(i,l["w"][0][0]) for i,l in enumerate(L) if not l["top"] and l["w"][0]]; n=len(q); k=sum(x==s0 for _,x in q); ix=dict(q); pr=[(i,x) for i,x in q if i+1 in ix]
        if n>5: o.append((sum(x==s0==ix[i+1] for i,x in pr),len(pr)*k*(k-1)/n/(n-1)))
    print("   plants A, sign",s0,Z(o))
print("  star pages minus plants",two(B["ZL","stars B",5],B["ZL","plants A",5]),"stars minus bathing",two(B["ZL","stars B",5],B["ZL","bathing B",5]))
