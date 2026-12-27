"""Reads run.pkl. python cleancore/report.py > cleancore/run.txt"""
import sys,pickle,numpy as np; from collections import defaultdict
D=pickle.load(open(sys.argv[1] if len(sys.argv)>1 else "cleancore/run.pkl","rb")); names=list(dict.fromkeys(k[0] for k in D)); V=[n for n in names if n[:2] in("ZL","IT")]; REAL=[n for n in names if n.startswith(("ms ","book "))]; FAKE=[n for n in names if n not in V+REAL]
QS=["1 like words crowd, %","2 end/start tie, mbit","3 sh before q, log odds","4 lengths of neighbors, r","5 alike two apart, %","6 page flavor, cosine","7 two leaves of a sheet, cosine","8 front foot/own back head, cosine","9 matching endings, mbit","10 rare words travel, %"]; F=["%+.1f","%+.0f","%+.2f","%+.3f","%+.0f","%+.2f","%+.2f","%+.2f","%+.0f","%+.1f"]
low={k:min(D[n,"L",k,0]["e"][8][-1] for n in REAL) for k in("full","core")}; low["thin"]=min(np.mean([x["e"][8][-1] for a,x in D.items() if a[0]==n and a[2]=="thin"]) for n in REAL)
def ok(x,q,kind,sign=1):
    """the protocol's mark: p x 10 <= .05 in all blocks together or in two blocks, claimed direction. 8: the star block (or, in manuscripts, all). 9: upper end of the range below the lowest real book"""
    e,p=x["e"][q],np.minimum(1,x["p"][q]*10)
    if q==8: return e[-1]+2*x["se"]<low[kind]
    if q==7 and "B stars" in x["bn"]: i=x["bn"].index("B stars"); return p[i]<=.05 and e[i]>0
    g=(p<=.05)&(np.nan_to_num(e)*sign>0); return bool(g[-1] or g[:-1].sum()>=2)
col=lambda x,q:x["bn"].index("B stars") if q==7 and "B stars" in x["bn"] else -1
def thin(n,al): return [x for a,x in D.items() if a[:3]==(n,al,"thin")]
print("Marks: * passes the protocol's line (p times 10 at most .05, two blocks or all together). 'thin' = full text thinned to the core's number of words: mean, 95%% range of the draws, share of draws that pass.\nQuestion 8 is judged on the star pages, question 9 against the lowest real book (full %.0f, thinned %.0f, core %.0f).\n"%(low["full"],low["thin"],low["core"]))
for n in V:
    for al in "LU":
        f,c=D[n,al,"full",0],D[n,al,"core",0]; t=thin(n,al); print(f"=== {n}, {'letters' if al=='L' else 'units'}: words full {f['words']} core {c['words']}; neighbors full {f['n'][1]} core {c['n'][1]}"+(f" thinned {np.mean([x['n'][1] for x in t]):.0f}" if t else ""))
        for q in range(10):
            g=lambda x:F[q]%x["e"][q][col(x,q)]+("*" if ok(x,q,"core" if x is c else "full") else " "); s=f"{QS[q]:36s} full {g(f):>8s}"
            if t: v=[x["e"][q][col(x,q)] for x in t]; sh=np.mean([ok(x,q,"thin") for x in t]); s+=f" | thin {F[q]%np.mean(v):>7s} [{F[q]%np.percentile(v,2.5)}, {F[q]%np.percentile(v,97.5)}] pass {100*sh:3.0f}%"
            s+=f" | core {g(c):>8s}"
            if t: s+=f" above {100*np.mean(c['e'][q][col(c,q)]>np.array(v)):3.0f}% of thinned"
            if q<5: s+=f" | core sheet range [{F[q]%c['lo'][q]}, {F[q]%c['hi'][q]}] z {c['z'][q][-1]:.1f}"
            if q==8: s+=f" | se full {f['se']:.1f} core {c['se']:.1f}"
            print(s); print("      core by block: "+", ".join(f"{b} {F[q]%c['e'][q][i]} (p {c['p'][q][i]:.3f})" for i,b in enumerate(c["bn"]+["all"])) if q!=8 else "      core by block: "+", ".join(f"{b} {F[q]%c['e'][q][i]}" for i,b in enumerate(c["bn"])))
        for k,x in(("full",f),("core",c)):
            print(f"   side numbers, {k}: alike two/one/three apart, % over chance "+"/".join("%.0f"%v for v in x["near"][0][:,-1])+f"; own page against other pages of the same sheet {x['own'][0]:+.3f} (p {x['own'][1]:.4f}); rare words against dealt words {100*(x['rare'][0][-1]/x['rare'][3][-1]-1):+.1f}% (p {x['rare'][4][-1]:.3f})")
            print("      front foot to back head minus back foot to front head: "+", ".join(f"{b} {d:+.2f}, {u} of {m} leaves, p {p:.3f}" for b,d,u,m,p in x["turn"]))
        if t: print("   thinned: alike two/one/three apart "+"/".join("%.0f"%v for v in np.mean([x["near"][0][:,-1] for x in t],0))+"; own page %.3f"%np.mean([x["own"][0] for x in t])+"; star turn %.2f"%np.mean([[z for z in x["turn"] if z[0]=="B stars"][0][1] for x in t]))
        print()
print("=== Yardsticks, letters (fakes and cipher also in units). Each cell: full > thinned (share that passes) > core. * = passes. Question 3 has no meaning in real languages; question 9 is only a size there.")
for n in REAL+FAKE:
    for al in "LU":
        if (n,al,"full",0) not in D: continue
        f,c=D[n,al,"full",0],D[n,al,"core",0]; t=thin(n,al); print(f"{n} [{al}] core {c['words']} words"); o=[]
        for q in range(10):
            if q==2 and n in REAL: continue
            w=[x["e"][q][col(x,q)] for x in t]; sg=np.sign(f["e"][q][-1]) if q in(2,3,4) else 1; k=lambda x,m:"*" if q!=8 and ok(x,q,m,sg) else ""; o.append(f"Q{q+1} {F[q]%f['e'][q][col(f,q)]}{k(f,'full')} > {F[q]%np.mean(w)} ({'' if q==8 else '%.0f%%'%(100*np.mean([ok(x,q,'thin',sg) for x in t]))}) > {F[q]%c['e'][q][col(c,q)]}{k(c,'core')}")
        print("    "+" | ".join(o[:5])+"\n    "+" | ".join(o[5:]))
print("\n=== How often cleaning alone makes or kills an effect in the yardsticks (same direction as in that text's full version)")
for grp,L in(("real",REAL),("fakes and cipher",FAKE)):
    for q in range(10):
        if q==8 or q==2 and grp=="real": continue
        r=defaultdict(list); m=0
        for n in L:
            f,c=D[n,"L","full",0],D[n,"L","core",0]; t=thin(n,"L"); sg=np.sign(f["e"][q][-1]) if q in(2,3,4) else 1; a,b,h=ok(f,q,"full",sg),ok(c,q,"core",sg),np.mean([ok(x,q,"thin",sg) for x in t])>=.5; m+=1; r[("full " if a else "- ")+("thinned " if h else "- ")+("core" if b else "-")].append(n)
        print(f"{grp:17s} {QS[q]:36s} of {m}: "+", ".join(f"[{k}] {len(v)}"+(" ("+"; ".join(v)+")" if k in("full thinned -","- - core") else "") for k,v in sorted(r.items(),key=lambda z:-len(z[1]))))
