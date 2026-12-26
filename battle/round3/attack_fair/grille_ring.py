"""(a) why the ring is harsher: the author's 14 tests and tolerances on our pages, for everybody; author's tolerance against our error width; what drives the refit's loss"""
from fair import *; import authors as Au
GMe=RV.GM; T14=GMe.V2_TOLERANCES
def LN(t): return [[Au.plain(w) for w in l] for b in t for p in b["pages"] for _,l in p["lines"]]
def m14(t): L=LN(t); return GMe.compute_all_metrics([w for l in L for w in l],L)
def j(a):
    i,r=a; J=hv(r)[1]; tg=m14(J); o=[GMe.score_against_voynich(m14(t),tg,T14) for t in store.get(i,r)[:20]]; return i,r,np.mean([x["passed_count"] for x in o]),np.mean([x["z_distance"] for x in o]),{k:np.mean([x["tests"][k]["candidate"] for x in o]) for k in T14}
if __name__=="__main__":
    RU,M=pickle.load(open(R3/"judge1_main.pkl","rb")); I=["REAL","kestrel","skribe","chain","shuffled","line","line2_pub","grille","grille_pub"]
    with PPE4() as p: O={(i,r):v for i,r,*v in p.map(j,[(i,r) for i in I for r in ROUNDS])}
    print("author's 14 tests, author's tolerances, target = our judged pages: passes per match, mean, z")
    for i in I: print(f"{i:12s}",[round(float(O[i,r][0]),1) for r in ROUNDS],"mean %.1f z %.2f"%(np.mean([O[i,r][0] for r in ROUNDS]),np.mean([O[i,r][1] for r in ROUNDS])))
    print("\ntest: author's tolerance | our error width (mean of 4) | tolerance/error || B1 value: judged, real half, refit, published, kestrel")
    for k,t in T14.items():
        e=np.mean([RU[r]["lingengyuan",k][1] for r in ROUNDS if ("lingengyuan",k) in RU[r]]); print(f"{k:24s}{str(t):22s}{e:7.3f} {t[1]/e:6.1f} || {RU['B1'].get(('lingengyuan',k),[np.nan])[0]:7.2f} "+" ".join(f"{O[i,'B1'][2][k]:7.2f}" for i in("REAL","grille","grille_pub","kestrel")))
    F=json.load(open(R3/"fits.json"))
    print("\nwhat drives the refit's loss: (made-real)/tolerance squared, share of the sum, at the chosen setting, 5 seeds")
    for m in ROUNDS:
        pg=RV.read(B/f"give/{m}.learn.txt"); L=[[re.sub("[^a-z]","",RV.dec(w)) or "o" for w in l.words] for p in pg for l in p.lines]; me=lambda X:GMe.compute_all_metrics([w for l in X for w in l],X); tg=me(L)
        for lab,S in (("chosen",F[m+".grille"]["setting"]),("published rates",{**F[m+".grille"]["setting"],**{k:RV.published(m[0])[k] for k in("zipf_s","chain_prob","copy_prob","mutate_prob","exact_rep_prob","suppress_p","novel_rate")}})):
            G=[me([l for p in RV.run_g(S,pg,s) for l in p]) for s in range(1500,1505)]; d={k:np.mean([((g[k]-tg[k])/(v[1] if v[0]=="abs" else 1))**2 for g in G]) for k,v in T14.items()}; s=sum(d.values()); print(m,lab,"distance %.2f"%math.sqrt(s/14),{k:f"{100*v/s:.0f}%" for k,v in sorted(d.items(),key=lambda x:-x[1])[:4]},"line end real/made %.1f %.1f"%(tg["line_end_enrichment"],np.mean([g["line_end_enrichment"] for g in G])),"line start %.1f %.1f"%(tg["line_start_enrichment"],np.mean([g["line_start_enrichment"] for g in G])),"author's own rule: passes %.1f"%np.mean([GMe.score_against_voynich(g,tg,T14)["passed_count"] for g in G]))
