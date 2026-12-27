"""Claim 6, page-first-line follow-up, RF with paragraph marks taken from ZL, volunteers without heavy pages."""
import sys,json; sys.path.insert(0,"human/attack_book"); import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from c345 import *
import c1
def rf(nm):
    P,_=read(nm); Z0={(p,l["n"]):l for p,L in read()[0].items() for l in L}; m=t=0
    for p,L in P.items():
        for l in L:
            z=Z0.get((p,l["n"])); t+=1
            if z: l["top"],l["last"]=z["top"],z["last"]; m+=1
    return P,m/t
_,H=read()
Q,sh=rf("RF"); print("RF with ZL paragraph marks, lines matched %.3f"%sh)
for n,f in SEC.items():
    R=rows(Q,H,f); D=defaultdict(list)
    for x in R:
        if x[6] or x[4]==0 or x[4]==x[5]-1 or x[10]: continue
        D[x[0]].append((x[1],x[2],0,x[3],x[4]/(x[5]-1),x[5],x[7],float(x[2]==1),x[9]))
    D={p:np.array(v,float) for p,v in D.items() if len(v)>=40 and len({q[0] for q in v})>=6}
    v,l,h=boot(D,slope([0,1,3,4,5,7]),500); print("  ",n,"fifth 1 minus 5",s(boot(D,lambda d:fifth(d)[:1])),"| drop with controls",s((-v[0],-h[0],-l[0])),"| same first sign",Z(alt(pages(Q,H,f))),"| repeat",Z(rep(pages(Q,H,f))))
print("\nPage's first line against later paragraph top lines (inner words), words on no other leaf, points")
def firstline(nm,drop=False,minpf=False,rest=False):
    P,_=rf(nm); al=[]; lf=lambda p:re.match(r"f\d*",p)[0]
    for lang in "AB":
        R=rows(P,H,lambda p,h:h.get("L")==lang); kn=defaultdict(set); [kn[x[11]].add(lf(x[0])) for x in R]
        by=defaultdict(lambda:([],[]))
        for x in R:
            if x[6] and 0<x[4]<x[5]-1 and not x[10]:
                pf=any(t[0] in "pf" or t in("cph","cfh") for t in x[11])
                if minpf and pf: continue
                by[x[0]][x[12]>0].append((x[9],100*(kn[x[11]]<={lf(x[0])}),100*pf))
        al+=[(p,a,b) for p,(a,b) in by.items() if len(a)>=2 and len(b)>=5]
    return al
for nm in ("ZL","IT","RF"):
    for pf in (False,True):
        a=firstline(nm,minpf=pf)
        for g,fn in (("all",lambda p:True),("stars",lambda p:H[p]["I"]=="S" and H[p]["L"]=="B"),("not stars",lambda p:not(H[p]["I"]=="S" and H[p]["L"]=="B"))):
            G={p:(np.array(x),np.array(y)) for p,x,y in a if fn(p)}; v=boot(G,lambda V:np.mean([x.mean(0)-y.mean(0) for x,y in V],0)); print("  ",nm,"words with p/f out" if pf else "all inner words   ",g,len(G),"pages: length",s(tuple(z[0] for z in v)),"| rare",s(tuple(z[1] for z in v)),"| has p/f",s(tuple(z[2] for z in v)))
print("\nVolunteers: next word identical"); vv=rep(V); k=sorted(range(len(vv)),key=lambda i:-vv[i][1])
for d in (0,1,2,3): print("  without the",d,"writers with most expected repeats",Z([vv[i] for i in k[d:]]))
print("  every writer weighs the same: mean of (seen minus expected)",np.round(np.mean([a-b for a,b in vv]),2)); print("  expected, top five",[round(vv[i][1],1) for i in k[:5]])
print("\nCLAIM 6 ink")
A=json.load(open("results/ink/aligned.json")); T_=lambda w:tuple(TOK.findall(w))
def cosb(a,b):
    A,B=[Counter(zip(("#",)+w,w+("#",))) for w in (a,b)]; return sum(A[k]*B[k] for k in A)/np.sqrt(sum(v*v for v in A.values())*sum(v*v for v in B.values()))
G=defaultdict(list); allw=[]
for l in A:
    if l["para_start"]: continue
    w=l["words"]; [allw.append((l["folio"],x["text"],x["density"])) for x in w if x["fit"]<=.25]
    for a,b in zip(w,w[1:]):
        if b["index"]==a["index"]+1 and max(a["fit"],b["fit"])<=.25 and a["text"].isalpha() and b["text"].isalpha() and b["index"]<l["n_text_words"]-1: G[l["folio"]].append((b["density"]-a["density"],cosb(T_(a["text"]),T_(b["text"])),a["density"],b["density"]))
x=np.array([q for v in G.values() for q in v]); d=x[:,0]; sd=d.std(); print("  pairs",len(x),"pages",len(G),"skew of change %.2f (dips should give clearly positive skew)"%(((d-d.mean())/sd)**3).mean(),"up over 1.5 sd",(d>1.5*sd).sum(),"down over 1.5 sd",(d<-1.5*sd).sum(),"| over 2 sd up, down",(d>2*sd).sum(),(d<-2*sd).sum())
sk=[]; ks=list(G)
for _ in range(2000): e=np.concatenate([np.array(G[ks[i]])[:,0] for i in r.integers(0,len(ks),len(ks))]); sk.append((((e-e.mean())/e.std())**3).mean())
print("  skew range",np.percentile(sk,[2.5,97.5]).round(2))
c=np.array([w[2] for w in allw]); pm={p:np.mean([w[2] for w in allw if w[0]==p]) for p in G}; y=np.array([w[2]-pm.get(w[0],np.nan) for w in allw]); X=np.array([[1,len(w[1])]+[w[1].count(k)/len(w[1]) for k in "aoeidyrlsnkctphq"] for w in allw]); ok=~np.isnan(y); b=np.linalg.lstsq(X[ok],y[ok],rcond=None)[0]; print("  share of within-page darkness spread explained by the word's own letters and length %.2f"%(1-((y-X@b)[ok]).var()/y[ok].var()))
f=lambda t,V:100*(np.mean([q[1] for v in V for q in v if q[0]>t])-np.mean([q[1] for v in V for q in v if q[0]<=t]))
g=lambda t,V:100*(np.mean([q[1] for v in V for q in v if q[0]>t])-np.mean([q[1] for v in V for q in v if q[0]<-t]))
for m in (1,1.5,2):
    V_=list(G.values()); bs=np.array([[h(m*sd,[V_[i] for i in r.integers(0,len(V_),len(V_))]) for h in (f,g)] for _ in range(3000)]); lo,hi=np.nanpercentile(bs,[2.5,97.5],axis=0); print(f"  jump over {m} sd: {(d>m*sd).sum()} dips; likeness after dip minus others {f(m*sd,V_):+.1f} [{lo[0]:+.1f},{hi[0]:+.1f}]; up jumps minus down jumps {g(m*sd,V_):+.1f} [{lo[1]:+.1f},{hi[1]:+.1f}]")
ex=[]; 
for v in G.values(): pass
W2=defaultdict(list)
for l in A:
    if not l["para_start"]:
        w=[T_(z["text"]) for z in l["words"] if z["text"].isalpha()]; W2[l["folio"]]+= [(w[i],w[i+1]) for i in range(len(w)-1)]
ex={p:[(cosb(a,b)-np.mean([cosb(a,v[j][1]) for j in r.integers(0,len(v),40)]),) for a,b in v] for p,v in W2.items()}
V_=list(ex.values()); mm=lambda V:100*np.mean([q[0] for v in V for q in v]); bs=[mm([V_[i] for i in r.integers(0,len(V_),len(V_))]) for _ in range(2000)]
print("  is there a thread to break? next word's likeness over the page's chance: %+.2f [%+.2f,%+.2f] points; mean likeness of neighbors %.1f"%(mm(V_),*np.percentile(bs,[2.5,97.5]),100*x[:,1].mean()))
