from pk import *
f=lambda x:f"{100*x:4.0f}"
def show(nm,S,B=1000):
    r=S.m(); b=S.boot(B); q=lambda k:"[%s,%s]"%tuple(f(np.nanpercentile(b[k],z)).strip() for z in(2.5,97.5))
    print(f"\n== {nm}: sheets {len(S.sh)} pages {len(S.G)} top words {S.nT.sum()} p/f {int(r['P'])}  k seen {int(S.O['k'].sum())} expected {S.E['k'].sum():.0f}  t seen {int(S.O['t'].sum())} expected {S.E['t'].sum():.0f}")
    print("  "+"  ".join(f"{k} {f(r[k])}{q(k)}" for k in KEY)+f"  cover_k {f(r['cover_k'])}")
    print("  known as:",sorted(((z or "-",round(100*r["as_"+(z or "nothing")])) for z in S.SG),key=lambda x:-x[1])); print(f"  redraws: k ahead of all {np.mean(b['k_lead']>0):.3f}  k>t {np.mean(b['as_k']>b['as_t']):.3f}  as_k>=hidden k {np.mean(b['as_k']>=b['hid_k']):.3f}  miss_k>thinning {np.mean(b['miss_k']>b['thin_k']):.3f} miss_k>=100% {np.mean(b['miss_k']>=1):.3f}")
def table(S):
    p=S.p.sum(0);print("  right sign: p | expected k, seen k | expected t, seen t")
    for z in "CSeaoyx$":
        i=[SI[s] for s in SL if s[1]==z]; print("   ",z,int(p[i].sum()),"|",*(f"{S.E[c][:,i].sum():.0f} {S.O[c][:,i].sum():.0f} |" for c in "kt"))
    for z in("^","^o","qo","x"):
        i=[SI[s] for s in SL if s[0]==z]; print("    left",z,int(p[i].sum()),"|",*(f"{S.E[c][:,i].sum():.0f} {S.O[c][:,i].sum():.0f} |" for c in "kt"))
for src in("ZL","IT"):
    for h in "123":
        G=load(src,h); S=Set(G); show(f"{src} scribe {h}",S); table(S)
        for k,v in S.page().items(): print("   page test",k,[round(float(x),2) for x in v])
        if h=="1":
            o=list(dict.fromkeys(g["s"] for g in G))
            for nm,z in(("odd",0),("even",1)): show(f"{src} scribe 1 {nm} sheets",Set([g for g in G if o.index(g["s"])%2==z]))
            show(f"{src} scribe 1, p only",Set(G,"p")); show(f"{src} scribe 1, f only",Set(G,"f"))
            show(f"{src} scribe 1, herbal only",Set([g for g in G if META[g['n']]['I']=="H"]))
    if src=="ZL":
        G=load("ZL","1"); R=Set(G); print("\nPLANTS, scribe 1: middle [2.5,97.5] of 40 draws")
        for kd in("K","Ks","M","Ms","T","N"):
            X=[];Y=[]
            for q in range(40):
                g,n=plant(G,kd,q,R); s=Set(g); X.append({**s.m(),"n":n}); 
                if q<15: z=s.page(200); Y.append([z["p>k"][3],z["p>t"][3],z["true k"][3],z["rate k"][2],z["rate t"][2]])
            print(" ",kd,"p",round(np.mean([x["n"] for x in X])),"  ".join(f"{k} {f(np.median([x[k] for x in X]))}[{f(np.percentile([x[k] for x in X],2.5)).strip()},{f(np.percentile([x[k] for x in X],97.5)).strip()}]" for k in KEY)); print("     z page p>k, p>t, true k, rate k, rate t",np.round(np.mean(Y,0),1),"sd",np.round(np.std(Y,0),1))
