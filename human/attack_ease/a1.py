"""Attack 1 and 2. Slips planted in the real words, tables relearned, whole sheets redrawn."""
from core import *
BASE={p:L for p,L in PG.items()}; PS=list(BASE)
def setpg(P): Q.PG=P; Q._m.clear(); Q.IT.clear(); Q.IT.update({p:Q.items(p) for p in P})
def tab(rule,cut,skip=None,half=False):
    d={}
    for p in Q.PG:
        x=[];z=[]
        for r,y,v in Q.IT[p]:
            if r!=rule or (skip and skip(p,y)): continue
            if y<=cut[0]: x.append(v)
            elif y>=cut[1]: z.append(v)
        d[p]=(sum(x),len(x),sum(z),len(z))
    return d
def test(d,n=1000):
    f=lambda ps:loss(np.array([d[p] for p in ps],float))[2]; return f(list(d)),*ci(boot(list(d),f,n))
H=(.5,.5000001); QU=(.25,.75)
def plant(rule,s,g):
    P={}
    for p,L in BASE.items():
        n=len(L); L2=[(f,list(l)) for f,l in L]; bot=[i for i in range(n) if i/(n-1)>.5 and not L[i][0]]; mid=[w for f,l in L if not f for w in l[1:-1] if w]
        if rule in("start","end"):
            k=0 if rule=="start" else -1
            for i in bot:
                if g.random()<s: L2[i][1][k]=mid[g.integers(len(mid))]
        elif rule=="avoid":
            st=[l[0] for f,l in L if not f and l[0]]
            for i in bot:
                if g.random()<s: L2[i][1][0]=st[g.integers(len(st))]
        elif rule=="flow":
            pos=[(i,k) for i in bot if g.random()<s for k in range(1,len(L[i][1])-1)]; ws=[L[i][1][k] for i,k in pos]
            for (i,k),j in zip(pos,g.permutation(len(ws))): L2[i][1][k]=ws[j]
        elif rule=="order":
            for i in bot:
                for k in range(1,len(L2[i][1])-1):
                    w=L2[i][1][k]
                    if w and g.random()<s: L2[i][1][k]=tuple(w[j] for j in g.permutation(len(w)))
        P[p]=[(f,l) for f,l in L2]
    return P
if __name__=="__main__":
    last={}
    for l in common.read("ZL"): last.setdefault(l["page"],[]).append((l["last"],sum(map(len,l["segs"])),len(l["segs"])))
    LA={p:[a for a,n,_ in v if n>=3] for p,v in last.items()}; GAP={p:[k>1 for a,n,k in v if n>=3] for p,v in last.items()}
    assert all(len(LA[p])==len(PG[p]) for p in PG); ix=lambda p,y:round(y*(len(PG[p])-1))
    A=[v for v in PG.values()]; print("sheets:",len({sheet(p) for p in PS}),"pages",len(PS))
    print("lines dropped as under 3 words on these pages:",sum(sum(n<3 for _,n,_ in last[p]) for p in PG),"of",sum(len(last[p]) for p in PG))
    li=[(a,ix_/(len(v)-1)>.5) for p in PG for v in [LA[p]] for ix_,a in enumerate(v) if not PG[p][ix_][0]]; print("paragraph-last lines: top half %.1f%%, bottom half %.1f%% of scored lines"%tuple(100*np.mean([a for a,b in li if b==k]) for k in (False,True)))
    for tg,cut in (("halves",H),("quarters",QU)):
        for r in RULES: print(f"{tg} {r:6s} whole sheets redrawn: loss %+.1f [%+.1f, %+.1f]"%test(tab(r,cut)),flush=True)
        f=lambda p,y:LA[p][ix(p,y)]; print(f"{tg} end, no paragraph-last lines: loss %+.1f [%+.1f, %+.1f]"%test(tab("end",cut,f)))
        f2=lambda p,y:not LA[p][ix(p,y)]; v=[(a,b) for p in PG for r,y,a in IT[p] for b in [LA[p][ix(p,y)]] if r=="end"]; print("   mean line-end score: ordinary %.2f, paragraph-last %.2f"%tuple(np.mean([a for a,b in v if b==k]) for k in(False,True)))
        for r in RULES: print(f"{tg} {r:6s} no lines broken by a drawing: loss %+.1f [%+.1f, %+.1f]"%test(tab(r,cut,lambda p,y:GAP[p][ix(p,y)])),flush=True)
    # is it chance? shuffle line places within a page
    g=np.random.default_rng(5)
    for r in("end","avoid"):
        for tg,cut in (("halves",H),("quarters",QU)):
            obs=test(tab(r,cut),2)[0]; it={p:[(y,v) for q,y,v in IT[p] if q==r] for p in PG}; N=[]
            for _ in range(2000):
                X=[]
                for p,q in it.items():
                    ys=np.array([y for y,_ in q]); v=np.array([v for _,v in q])[g.permutation(len(q))]; a=ys<=cut[0]; b=ys>=cut[1]; X.append((v[a].sum(),a.sum(),v[b].sum(),b.sum()))
                N.append(loss(np.array(X,float))[2])
            print(f"shuffled places, {r} {tg}: observed {obs:+.1f}, chance spread {np.std(N):.1f}, two-sided share as large {np.mean(np.abs(N)>=abs(obs)):.3f}",flush=True)
    # chance baseline taken separately per half
    out={}
    for p in PG:
        S,E,pj,pb=Q.table(p); n=len(PG[p]); o={}
        for h in(0,1):
            Ls=[l for i,(f,l) in enumerate(PG[p]) if not f and (i/(n-1)>.5)==bool(h)]
            m=[w for l in Ls for w in l[1:-1] if w]
            if not m: continue
            s0=np.mean([S[w[0]] for w in m]); e0=np.mean([E[w[-1]] for w in m]); pr=[(l[k-1][-1],l[k][0]) for l in Ls for k in range(2,len(l)-1) if l[k-1] and l[k]]
            st=[S[l[0][0]]-s0 for l in Ls if l[0]]; en=[E[l[-1][-1]]-e0 for l in Ls if l[-1]]; o["start",h]=(sum(st),len(st)); o["end",h]=(sum(en),len(en))
            if pr: a,b=zip(*pr); M=np.array([[pj(x,y) for y in b] for x in a]); o["flow",h]=(np.trace(M)-M.mean()*len(a),len(a))
        out[p]=o
    for r in("start","end","flow"): print(f"halves {r:6s} chance taken within each half: loss %+.1f [%+.1f, %+.1f]"%test({p:(*o.get((r,0),(0,0)),*o.get((r,1),(0,0))) for p,o in out.items()}))
    # odd joins
    rare={}
    for p in PG:
        pb=Q.table(p)[3]; n=len(PG[p]); c=[0,0,0,0]
        for i,(f,l) in enumerate(PG[p]):
            if f: continue
            h=2*(i/(n-1)>.5)
            for w in l[1:-1]:
                if w: q=("#",)+w+("#",); c[h]+=min(pb(a,b) for a,b in zip(q,q[1:]))<-3; c[h+1]+=1
        rare[p]=c
    f=lambda ps:(lambda A:100*(A[2]/A[3]-A[0]/A[1]))(np.array([rare[p] for p in ps],float).sum(0)); A=np.array(list(rare.values())).sum(0); print("words with a rare join (8x under chance): top %.2f%% bottom %.2f%%"%(100*A[0]/A[1],100*A[2]/A[3]),"difference %+.2f [%+.2f, %+.2f] points"%(f(list(rare)),*ci(boot(list(rare),f))),flush=True)
    print("\nPLANTED slips, bottom half, 12 plants each: mean loss found | share called EASY | share with range above 0")
    for r in RULES:
        for s in(.1,.25,.5,1):
            z=[]
            for k in range(12 if r!="order" or s<1 else 4): setpg(plant(r,s,np.random.default_rng(100+k))); z.append(test(tab(r,H),300))
            z=np.array(z); print(f"  {r:6s} {int(100*s):3d}%: {z[:,0].mean():+6.1f} | {np.mean(z[:,2]<25):.2f} | {np.mean(z[:,1]>0):.2f}",flush=True)
