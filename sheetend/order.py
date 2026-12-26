import sys; sys.path.insert(0,"sheetend"); sys.path.append("order/attack")
from run import *; import run
try:
    from core import it2a
except Exception as e: print(e)
G2=it2a(); show("IT2a, three B groups",load(B,ain,G2)); show("IT2a, stars",load(["stars, scribe 3"],ain,G2),5000); show("IT2a, bathing",load(["bathing, scribe 2"],ain,G2),5000)
def rates(s): 
    o={}
    for k,ps in s.items():
        for n,L in ps:
            x=[y for l in L for w in l for y,_ in ain(w)]; o[n]=(sum(x),len(x))
    return o
for rd,G in(("ZL",groups()),("IT2a",G2)):
  for g in("stars, scribe 3","bathing, scribe 2"):
    s=G[g]; ks=sorted(s); r=rates(s); sh=np.array([sum(r[n][0] for n,_ in s[k])/sum(r[n][1] for n,_ in s[k]) for k in ks])
    print(f"\n{rd} {g}: sheet rates",dict(zip(ks,sh.round(2))),"by rate:",[ks[i] for i in np.argsort(sh)])
    al=list(itertools.permutations(range(len(ks)))); rough=lambda p,v:sum((v[a]-v[b])**2 for a,b in zip(p,p[1:]))
    R=np.array([rough(p,sh) for p in al])
    for kind in("words","pairs","threes"):
        U=[[[w for w in l if not ain(w)] for _,p in s[k] for l in p] for k in ks]; p=path(matrix(U,kind)); v=rough(p,sh)
        print("  order without -ain/-aiin words,",kind,[ks[i] for i in p],"steps %.3f, chance %.4f"%(v,np.mean(R<=v+1e-12)),"tau with rate %.2f"%tau(p,list(np.argsort(sh))))
    if g[0]=="s":
        # look only: whole page sequences. four pages kept in leaf order; three ways to lay the six sheets
        q=lambda n:(r[n][0]+.5)/(r[n][1]+1); lf={k:[[q(n) for n,_ in s[k] if key(n)[0]==f] for f in sorted({key(n)[0] for n,_ in s[k]})] for k in ks}
        rg=lambda x:sum((a-b)**2 for a,b in zip(x,x[1:]))
        nest=lambda p:[v for i in p for v in lf[ks[i]][0]]+[v for i in p[::-1] for v in lf[ks[i]][1]]; chain=lambda p:[v for i in p for l in lf[ks[i]] for v in l]
        for nme,f in(("nested",nest),("one after another",chain)):
            v=np.array([rg(f(p)) for p in al]); o=np.argsort(v); print("  ",nme,"smoothest",[[ks[i] for i in al[j]] for j in o[:3]],v[o[:3]].round(3),"middle",np.median(v).round(3),"| today's order as",nme,rg(f(tuple(range(6)))).__round__(3),"rank",int((v<rg(f(tuple(range(6))))).sum()+1))
        d=[np.mean(lf[k][1])-np.mean(lf[k][0]) for k in ks]; print("   second leaf minus first leaf",np.round(d,2))
