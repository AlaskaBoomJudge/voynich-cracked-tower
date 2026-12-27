"""Follow-up, NOT in the protocol, made after seeing run.txt: is the 'folded order' signal real, or a habit of right-hand and left-hand pages? And how fair is the planted drift?"""
import sys; sys.path[:0]=["across"]
from run import *
JO=[(x,y) for x in NM for y in NM if x!=y]
def roles(t,sheets,r,N=4000,part=True):
    """each of the 12 joins: own sheet minus the same join taken between different sheets of the same group; shuffles deal the second page among those sheets"""
    g=defaultdict(list)
    for s in sheets: g[grp(FOUR[s][0])].append(s)
    g={k:v for k,v in g.items() if len(v)>1}; val={j:[] for j in JO}; nul={j:0 for j in JO}; n=sum(map(len,g.values())); one={}
    for v in g.values():
        ns=[m for s in v for m in FOUR[s]]; B=t.part(ns,*((2/3,1) if part else (0,1))); A=t.part(ns,*((0,1/3) if part else (0,1))); B-=B.mean(0); A-=A.mean(0); E=cos(B,A); k=len(v); q=np.array([r.permutation(k) for _ in range(N)])
        for x,y in JO:
            m=E[np.arange(k)*4+NM.index(x)][:,np.arange(k)*4+NM.index(y)]; bg=m.mean(); val[x,y]+=[m[i,i]-bg for i in range(k)]; nul[x,y]=nul[x,y]+(m[np.arange(k),q]-bg).sum(1)/n; 
    return {j:np.mean(val[j]) for j in JO},nul
def show(t,sheets,r):
    o,z=roles(t,sheets,r); p=lambda f:(f(o),float((1+(abs(f(z))>=abs(f(o))-1e-12).sum())/4001)); f2=lambda x:"%+.3f p %.3f"%x
    print("   single joins",{f"{x}>{y}":f2(p(lambda d:d[x,y])) for x,y in [("af","ab"),("bf","bb"),("ab","bf"),("bb","af"),("ab","af"),("bb","bf"),("bf","ab"),("af","bb")]})
    J=lambda d,k:sum(d[a,c] for a,c in zip(ORD[k],ORD[k][1:]))/3; K=lambda d,k:sum(d[c,a] for a,c in zip(ORD[k],ORD[k][1:]))/3
    print("   orders",{k:f2(p(lambda d:J(d,k))) for k in "FOI"},"backwards",{k:f2(p(lambda d:K(d,k))) for k in "FOI"})
    print("   arrows",{k:f2(p(lambda d:J(d,k)-K(d,k))) for k in "FOI"},"| turn the leaf minus back again",f2(p(lambda d:(d["af","ab"]+d["bf","bb"]-d["ab","af"]-d["bb","bf"])/2)),"| F minus O (bf>bb against bb>af)",f2(p(lambda d:d["bf","bb"]-d["bb","af"])),"| F minus I (af>ab against bb>af)",f2(p(lambda d:d["af","ab"]-d["bb","af"])))
def bk(a):
    f,k=a; W=words(f); r=np.random.default_rng(99+k); o=[]
    for w in "FOI":
        full=[R4[s][x] for s in FOUR for x in ORD[w]]
        if len(W)<=need(full)+10: continue
        t=T(deal(W,full,r.integers(len(W)-need(full)))[0]); d,z=roles(t,list(FOUR),r,1000); J=lambda d,k:sum(d[a,c] for a,c in zip(ORD[k],ORD[k][1:]))/3
        F=d["bf","bb"]-d["bb","af"]; o.append((w,max("FOI",key=lambda k:J(d,k))==w,(1+(z["bf","bb"]-z["bb","af"]>=F).sum())/1001 if w=="F" else (1+(z["bf","bb"]-z["bb","af"]<=F).sum())/1001))
    return o
def spread(t):
    X=[t.part(SHEETS[s]) for s in STAR]; return np.mean([((x-x.mean(0))**2).sum(1).sum()/(len(x)-1) for x in X]),((np.array([x.mean(0) for x in X])[[0,5]][0]-np.array([x.mean(0) for x in X])[5])**2).sum()
if __name__=="__main__":
    r=np.random.default_rng(11); P={s:text(s) for s in("ZL","IT")}
    print("A. joins against the same join between other sheets (right/left page habits and group habits cancel)")
    for e in P:
        t=T(P[e])
        for k,S in(("all","ABCDEFGMQST"),("plants label 1",None),("stars","T"),("bathing","M"),("plants label 2",0)):
            ss=[s for s in FOUR if (s[0] in S if S else grp(FOUR[s][0])==(("1","A","H") if S is None else ("2","B","H")))]; print(e,k,len(ss)); show(t,ss,r)
    big=[(str(p),k) for p in sorted(Path("data/raw/medieval_books").glob("*.txt")) if p.stat().st_size>80000 for k in range(3)]
    with ProcessPoolExecutor(8) as ex: B=[x for o in ex.map(bk,big) for x in o]
    print("   books: right order best of F/O/I",{w:round(np.mean([x[1] for x in B if x[0]==w]),2) for w in "FOI"},"F minus O or O/I minus F, one-sided p<=.05",{w:round(np.mean([x[2]<=.05 for x in B if x[0]==w]),2) for w in "FOI"})
    print("B. star section, Astra's order: F against O and I, all-three score; page names shuffled inside sheets")
    for e in P:
        ix,Q=mats(T(P[e])); f=lambda sp:np.array([max(score(ix,Q,q)[3] for bk in(0,1) for q in [seq(sp,o,bk)] for q in(q,q[::-1])) for o in "FOI"]); o=f(SP)
        z=[]
        for _ in range(3000):
            sp=[]
            for s in SP: m=r.permutation(NM); sp.append({x:s[y] for x,y in zip(NM,m) if y in s})
            z.append(f(sp))
        z=np.array(z); print(e,"best F,O,I",o.round(2),"F lead %.2f, any order leads the next by as much in %.3f of shuffles; best as high %.4f"%(o[0]-max(o[1:]),(np.diff(np.sort(z,1),axis=1)[:,-1]>=o[0]-max(o[1:])).mean(),(z.max(1)>=o.max()).mean()))
        for i in range(6): sp=SP[:i]+SP[i+1:]; print("     without",SHEETS[STAR[i]][0][1:-1],f(sp).round(2),end="")
        # recto/verso habit out: deal the versos of the star section to other rectos, keep everything else
        lf=[(s,x,y) for s in range(6) for x,y in(("af","ab"),("bf","bb")) if y in SP[s]]; g=lambda M,p:np.mean([M[ix[SP[a[0]][a[1]]],ix[SP[lf[j][0]][lf[j][2]]]] for a,j in zip(lf,p)]); h=lambda M,p:np.mean([M[ix[SP[lf[j][0]][lf[j][2]]],ix[SP[a[0]][a[1]]]] for a,j in zip(lf,p)]); I=range(len(lf)); pp=[r.permutation(len(lf)) for _ in range(4000)]
        for i,n in enumerate(("page","bottom-top","words")): a=g(Q[i],I); za=np.array([g(Q[i],p) for p in pp]); d=a-h(Q[i],I); zd=np.array([g(Q[i],p)-h(Q[i],p) for p in pp]); print(f"\n     11 leaves, {n}: front to back {a:+.2f} against {za.mean():+.2f} when backs are swapped, p {(za>=a).mean():.3f}; minus back to front {d:+.2f} against {zd.mean():+.2f}, two-sided p {(abs(zd-zd.mean())>=abs(d-zd.mean())).mean():.3f}",end="")
        print()
    print("C. how fair is the planted drift? spread of pages inside a sheet, squared distance between the end sheets")
    print("   real",np.round(spread(T(P["ZL"])),4),"planted",np.mean([spread(T(plant(P["ZL"],"F",0,0,r))) for _ in range(20)],0).round(4))
    print("D. part 1 power for a smaller share of words taken from the mate")
    for fr in(.02,.04,.06):
        w=[]
        for _ in range(12):
            Q=dict(P["ZL"])
            for s,p in FOUR.items():
                q=[Q[p[i]] for i in r.permutation(4)]; m=dict(PAIR["face"]); m.update({y:x for x,y in PAIR["face"]})
                for i,x in enumerate(NM): pool=[w_ for l in q[NM.index(m[x])] for w_ in l[0]]; Q[p[i]]=[([pool[r.integers(len(pool))] if r.random()<fr else w_ for w_ in l[0]],*l[1:]) for l in q[i]]
            x=p1(T(Q),list(FOUR),draws=10,N=600); w.append(x["d"]>0 and x["p"]<=.05)
        print("  ",fr,np.mean(w))
    print("E. part 5 again: the top-to-bottom shift along the axis for all 360 sheet orders (is Astra's axis special?)")
    for e in P:
        t=T(P[e]); X=np.array([t.part(SHEETS[s]).mean(0) for s in STAR]); d=[(t.part(SHEETS[s],.5,1)-t.part(SHEETS[s],0,.5)) for s in STAR]; ob=(t.part(OTH,.5,1)-t.part(OTH,0,.5)).mean(0); v=[]
        for p in itertools.permutations(range(6)):
            y=[]
            for s in range(6): k=[i for i in range(6) if i!=s]; q=np.array([p[i] for i in k],float); q-=q.mean(); w=q@X[k]; w/=np.linalg.norm(w); y+=list((d[s]-ob)@w)
            v.append(np.mean(y))
        v=np.array(v); print(e,"Astra %.4f, share of orders with as large a shift either way %.3f"%(v[0],(abs(v)>=abs(v[0])-1e-12).mean())," by sheet",[round(float((d[s]-ob).mean(0)@((np.arange(6)-2.5)@X/np.linalg.norm((np.arange(6)-2.5)@X))),3) for s in range(6)])
