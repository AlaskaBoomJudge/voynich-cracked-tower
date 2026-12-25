import sys; sys.argv=["x"]; exec(open("levels/anchors.py",encoding="utf8").read().split("J=[(")[0]); import json
lv=open("levels/levels.py",encoding="utf8").read(); exec("def edges"+lv.split("def edges")[1].split("LV=[")[0]); M=11300
def sty(s): return [w for nn,L in PG if (meta.get(nn) or {}).get("L")==s for l in L for w in l[0]]
def f(p,s=.1): w=norm(open(p,encoding="utf8",errors="ignore").read()); i=int(s*max(0,len(w)-M)); return w[i:i+M]
VB=sty("B"); T={"Voynich A":sty("A")[:M],"Voynich B":VB[:M]}
T["Latin medicine"]=f(B+"latin_platearius_practica.txt"); T["Latin herbal"]=f(B+"latin_herbarium_egerton747.txt"); T["Latin stars"]=f(B+"latin_michael_scot_liber_introductorius.txt")
T["Italian"]=f(B+"italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt"); T["Castilian"]=f(B+"castilian_sevillana_medicina.txt"); T["German"]=f("data/raw/rt2026/lm_german.txt"); T["Old Turkish"]=f("data/raw/old_turkish/turkish_dede_korkut_dresden.txt")
def chain(b):
    s=" ".join(b)+" "; ch={}
    for i in range(2,len(s)): ch.setdefault(s[i-2:i],[]).append(s[i])
    o=list(s[:2]);k=0
    while k<M+5: c=ch["".join(o[-2:])]; x=c[rng.integers(len(c))]; o.append(x); k+=x==" "
    return "".join(o).split()[:M]
T["Fake: letter chain"]=chain(VB); T["Fake: self-copying"]=f("data/raw/rt2026/data__controls__selfcitation__selfcite_seed1.txt",0)
nice=lambda w:(w.replace("C","ch").replace("S","sh").replace("K","ckh").replace("T","cth").replace("P","cph").replace("F","cfh"))
def mi(a,b,k=25):
    ta=[x for x,_ in Counter(a).most_common(k)]; tb=[x for x,_ in Counter(b).most_common(k)]; ia={x:i for i,x in enumerate(ta)}; ib={x:i for i,x in enumerate(tb)}
    p=np.array([(ia[x],ib[y]) for x,y in zip(a,b) if x in ia and y in ib])
    def g(q): m=np.zeros((k,k)); np.add.at(m,(q[:,0],q[:,1]),1); m/=m.sum(); e=m.sum(1,keepdims=True)*m.sum(0,keepdims=True); z=m>0; return (m[z]*np.log2(m[z]/e[z])).sum()
    return g(p)-np.mean([g(np.c_[p[:,0],rng.permutation(p[:,1])]) for _ in range(10)])
O={}; print(f"{'':20s} start-middle middle-end start-end | cover of cube 25x40x20 | spots used, spots expected 5+ but empty")
for t,w in T.items():
    e=edges(w); p=[e[x] for x in w]; cs=[Counter(x[i] for x in p) for i in range(3)]; ax=[[x for x,_ in c.most_common(k)] for c,k in zip(cs,(25,40,20))]; ix=[{x:i for i,x in enumerate(a)} for a in ax]
    full=Counter(p); ex={}; pts=[]; gap=[]
    for i,a in enumerate(ax[0]):
        for j,b in enumerate(ax[1]):
            for k,c in enumerate(ax[2]):
                n=full[(a,b,c)]; x=cs[0][a]*cs[1][b]*cs[2][c]/len(w)**2
                if n: pts.append([i,j,k,n,round(float(np.log2((n+.5)/(x+.5))),2)])
                elif x>=5: gap.append([i,j,k,round(x,1)])
    mm=[mi([x[a] for x in p],[x[b] for x in p]) for a,b in((0,1),(1,2),(0,2))]; O[t]=dict(ax=[[nice(x) if "Voy" in t or "Fake: l" in t else x for x in a] for a in ax],pts=pts,gap=gap,mi=[round(float(x),2) for x in mm],n=len(w),cov=round(100*sum(q[3] for q in pts)/len(w)))
    print(f"{t:20s} {mm[0]:10.2f} {mm[1]:10.2f} {mm[2]:9.2f} | {O[t]['cov']}% | {len(pts)}, {len(gap)}",flush=True)
v=np.array([O[t]["mi"] for t in O]); s=v.std(0); names=list(O)
for q in("Voynich A","Voynich B"): d=np.sqrt((((v-v[names.index(q)])/s)**2).mean(1)); print(q,"nearest:",", ".join(f"{names[i]} {d[i]:.2f}" for i in np.argsort(d)[1:]))
json.dump(O,open("cube/data.json","w",encoding="utf8"),ensure_ascii=False)
