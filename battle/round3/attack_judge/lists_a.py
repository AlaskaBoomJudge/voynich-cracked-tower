"""(a) values, duplicates, meaningless tests, boards without duplicates or lists"""
from ajlib import *
O={i:lists({r:MU[i,r] for r in RS},USE) for i in RK+SD+["REAL"]}; R=ranks(O,RK,LS); b=json.load(open(B/"round3/board.json"))
print("own rescoring against board.json: largest gap 34 tests %.1e, lists %.1e, ranks %.1e"%(max(abs(s34(i)-b["j1"][i]) for i in RK),max(abs(O[i]-np.array(b["lists"][i])).max() for i in RK),max(abs(R[i]-b["rank"][i]) for i in RK)))
one=[j for j,t in enumerate(A34) if t[1] in ONE]; print("one-sided among the 34:",[A34[j][1] for j in one],"-> the real half scores there by construction",[round(float(MU["REAL",r][one].mean()),2) for r in RS],"| real half without them, by kinds: %.1f"%(100*np.mean([np.mean([np.mean([MU["REAL",r][A34.index(t)] for t in T34[k] if t[1] not in ONE]) for k in KK if any(t[1] not in ONE for t in T34[k])]) for r in RS])))
print("\n## new lists, value of zero point, error, real other half; share of 640 ranked texts with no value; mean marks: kestrel skribe drift line grille; spread of marks over the 16 programs")
for r in ("A1","B1"):
    for l in LS[4:]:
        for j in USE[r][l]:
            t=KEY[r][j]; z=np.concatenate([Z[i,r][:,j] for i in RK]); c,e,o=RU[r][t]; v=[M[i,r][n].get(t,np.nan) for i in RK for n in range(40)]; m=[MU[i,r][j] for i in RK]
            print(f"{r} {l[:5]} {t[1]:24s} {c:9.4f} err {e:8.4f} ({100*e/max(abs(c),1e-9):4.0f}%) real {o:9.4f} none {100*np.mean(~np.isfinite(z)):4.0f}% default(1.0) {100*np.mean(np.array(v)==1.0):4.0f}% | "+" ".join("%.2f"%MU[i,r][j] for i in ("kestrel","skribe","drift","line","grille"))+f" | {np.std(m):.2f}")
print("missing in B:",[k[1] for k in RU["A1"] if k not in RU["B1"] and k[0] in LS],"in A:",[k[1] for k in RU["B1"] if k not in RU["A1"] and k[0] in LS])
# ---------- duplicates: same number over all texts, up to a straight line
def groups(cut,ids=RK+SD,verbose=False):
    out={}
    for r in RS:
        n=len(A34); V=np.array([[m.get(t,np.nan) for t in KEY[r]] for i in ids for m in M[i,r]],float); V=np.c_[V]; V=np.where(np.isfinite(V),V,np.nanmean(np.where(np.isfinite(V),V,np.nan),0)); s=V.std(0); C=np.corrcoef(np.where(s>0,V,np.random.default_rng(0).normal(size=V.shape)).T); par=list(range(V.shape[1]))
        def f(a):
            while par[a]!=a: a=par[a]
            return a
        for a in range(n,V.shape[1]):
            for c in range(a+1,V.shape[1]):
                if abs(C[a,c])>cut: par[f(c)]=f(a)
        G=defaultdict(list); [G[f(a)].append(a) for a in range(n,V.shape[1])]; out[r]=list(G.values())
    return out
print("\n## same number twice or more (|correlation| > 0.9999 over 21 programs x 40 texts), match A1; and pairs across/inside")
G4=groups(.9999); G99=groups(.99); G95=groups(.95)
for g in G4["A1"]:
    if len(g)>1: print("  =", " | ".join(f"{KEY['A1'][j][0]}: {KEY['A1'][j][1]}" for j in g))
print("near-twins, > 0.99 (groups touching the two new lists):")
for g in G99["A1"]:
    if len(g)>1 and any(KEY["A1"][j][0] in LS[4:] for j in g): print("  ~", " | ".join(f"{KEY['A1'][j][0]}: {KEY['A1'][j][1]}" for j in g))
for r in RS: print(r,"tests",sum(len(g) for g in G4[r]),"different at .9999",len(G4[r]),"at .99",len(G99[r]),"at .95",len(G95[r]))
def first(G,ls=LS):
    """keep one of each group: in the oldest list (order of LS)"""
    keep={r:set(min(g) for g in G[r]) for r in RS}; return {r:{l:np.array([j for j in USE[r][l] if j in keep[r]],int) for l in ls} for r in RS}
def board(name,use,ids=RK):
    ls=list(use["A1"]); q={i:lists({r:MU[i,r] for r in RS},use) for i in ids}; k=ranks(q,ids,ls); o=sorted(ids,key=k.get); print(f"{name} [{'/'.join(str(sum(len(x) for x in use[r].values())) for r in ('A1','B1'))} tests]: "+", ".join(f"{i} {k[i]:.1f}" for i in o)); return k
sub=lambda ls,U=USE:{r:{l:U[r][l] for l in ls} for r in RS}
def pooled(U,name):
    v={i:np.mean([100*MU[i,r][np.concatenate([U[r][l] for l in LS if l!=AU.get(i)])].mean() for r in RS]) for i in RK}; print(name+": "+", ".join(f"{i} {v[i]:.1f}" for i in sorted(v,key=lambda i:-v[i])))
print("\n## boards"); board("all six",USE); board("old four",sub(LS[:4])); board("without adourish",sub([l for l in LS if l!="adourish"])); board("without lingengyuan",sub([l for l in LS if l!="lingengyuan"])); board("two new only",sub(LS[4:]))
D4,D99,D95=first(G4),first(G99),first(G95)
print("kept per list A1:",{l:[len(D[ 'A1'][l]) for D in (D4,D99,D95)] for l in LS},"of",{l:len(USE['A1'][l]) for l in LS})
board("one copy of each number (.9999, kept in oldest list)",D4); board("same, .99",D99); board("same, .95",D95)
rev={r:{l:np.array([j for j in USE[r][l] if j in {max(g) for g in G99[r]}],int) for l in LS} for r in RS}; board("same, .99, kept in newest list",rev)
bad={"line_end_enrichment","line_start_enrichment","excess_page_mi","M2","M4","M9","M6"}; dead={r:{l:np.array([j for j in USE[r][l] if KEY[r][j][1] not in bad],int) for l in LS} for r in RS}; board("without line-edge ratios, 50-page tie, M2 M4 M6 M9",dead); board("two new only, without those",sub(LS[4:],dead))
pooled(USE,"no ranks, all tests in one pile, own list out"); pooled(D99,"one pile, one copy each (.99)")
for S,n in ((("line3",),"line maker v3 in place of v2"),(("line4",),"v4"),(("line1",),"v1"),(("line2_pub",),"v2 published")): board("ranked with "+n,USE,[i for i in RK if i!="line"]+list(S))
board("grille as published in place of refit",USE,[i for i in RK if i!="grille"]+["grille_pub"])
