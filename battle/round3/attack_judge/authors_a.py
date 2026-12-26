"""(a) the two new lists against the authors' own calls: stored values made again; 100 shuffles (author's default) against our 30; author's seed 42; how much a seed alone moves each test (in error widths)"""
from judge3 import *; import warnings; warnings.filterwarnings("ignore")
RU,M=pickle.load(open(R3/"judge1_main.pkl","rb")); H=Path(__file__).resolve().parent
def authors_ado(t,n,seed,para=False):
    from types import SimpleNamespace as NS
    if para: P=[NS(lines=[NS(kind="P0",words=[Au.plain(w) for w in l],gaps=["."]*(len(l)-1),starts_paragraph=ps) for ps,l in p["lines"]]) for b in t for p in b["pages"]]; x=ME.from_manuscript(P,GL.findall)
    else: x=ME.from_words([[[Au.plain(w) for w in l] for _,l in p["lines"]] for b in t for p in b["pages"]],GL.findall)
    return ME.measure_all(x,n=n,seed=seed)
def f(a):
    i,r,n=a; t=halves(*ROUNDS[r])[1] if i=="JUDGED" else get(i,r)[n]; o={}
    o["stored"]={**ado(t,9000+n),**ling(t,9000+n)}; o["n100"]=authors_ado(t,100,9000+n); o["para"]=authors_ado(t,30,9000+n,True)
    o["seeds"]=[{**ado(t,s),**ling(t,s)} for s in range(6)]; o["s42"]=ling(t,42); return a,o
if __name__=="__main__":
    with PPE(4) as p: O=dict(p.map(f,[(i,r,n) for i in ("JUDGED","kestrel","skribe","line","grille") for r in ROUNDS for n in range(1 if i=="JUDGED" else 3)]))
    bad=[(a,k) for a,o in O.items() if a[0]!="JUDGED" for l in("adourish","lingengyuan") for k in o["stored"] if (l,k) in M[a[0],a[1]][a[2]] and not math.isclose(o["stored"][k],M[a[0],a[1]][a[2]][l,k],rel_tol=1e-9,abs_tol=1e-12) and o["stored"][k]==o["stored"][k]]; print("stored values that do not come out again:",len(bad),bad[:5])
    print("shift in error widths (mean over texts, largest): 100 against 30 shuffles | paragraph breaks told | author's seed 42 | spread over 6 seeds")
    for l in("adourish","lingengyuan"):
        for k in O["kestrel","A1",0]["stored"]:
            if (l,k) not in RU["A1"]: continue
            e=lambda a:RU[a[1]].get((l,k),(0,np.nan))[1]; z=lambda key:[abs(o[key][k]-o["stored"][k])/e(a) for a,o in O.items() if k in o[key] and (l,k) in RU[a[1]]]; g=lambda v:"%.2f %.2f"%(np.nanmean(v),np.nanmax(v)) if len(v) else "   -     "
            sp=[np.nanstd([s[k] for s in o["seeds"]],ddof=1)/e(a) for a,o in O.items() if (l,k) in RU[a[1]]]
            if max(np.nanmax(z("n100")) if z("n100") else 0,np.nanmax(z("para")) if z("para") else 0,np.nanmax(sp))>.05: print(f"{l[:6]} {k:22s} {g(z('n100'))} | {g(z('para'))} | {g(z('s42'))} | {np.nanmean(sp):.2f}")
    # line-edge ratios: which signs reach 50 at the edge
    for r in("A1","A2","B1","B2"):
        t=halves(*ROUNDS[r])[1]; L=[[Au.plain(w) for w in l] for b in t for p in b["pages"] for _,l in p["lines"]]; print(r,"words",sum(map(len,L)),"lines",len(L),"signs seen 50+ times at line end",{k:v for k,v in Counter(l[-1][-1] for l in L).items() if v>=50},"and m",Counter(l[-1][-1] for l in L)["m"],"| at line start",{k:v for k,v in Counter(l[0][0] for l in L).items() if v>=50},"| pages",sum(len(b["pages"]) for b in t),"| 1/50 of the text =",sum(map(len,L))//50,"words")
        v={i:[M[i,r][n]["lingengyuan","line_end_enrichment"] for n in range(40)] for i in("kestrel","skribe","drift","line","grille")}; c,e,_=RU[r]["lingengyuan","line_end_enrichment"]; print("   line-end ratio: target %.1f, full marks from %.1f to %.1f;"%(c,c-e,c+e),{i:"%.1f to %.1f"%(min(x),max(x)) for i,x in v.items()})
    # judged-only words
    for r in("A1","B1"):
        L,J=halves(*ROUNDS[r]); a,b=set(T.words_of(L)),set(T.words_of(J)); only=b-a; print(r,"% of words that stand only on judged pages:",{i:round(100*float(np.mean([np.mean([w in only for w in T.words_of(t)]) for t in get(i,r)])),2) for i in("kestrel","skribe","e3","pen","line","line1","line3","line4","line2_pub","grille","grille_pub","chain")})
