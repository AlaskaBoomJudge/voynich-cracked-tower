from lib import *
X=voy();A,pg=allpairs(X);d=A[:,2]-A[:,1];v=simv(X,A)
W=[(X[k].w[i],X[k].w[j]) for k,i,j,_,_ in A]; names=list(pg); odd=np.array([leaf(names[p])%2 for p in A[:,3]])==1
K=A[:,0].max()+1; n=A[:,4]; npair=n*(n-1)/2
c={g:(d==g)-np.maximum(n-g,0)/npair for g in range(1,7)}  # coefficient, sums to 0 per stretch
mu=(np.bincount(A[:,0],v,K)/np.bincount(A[:,0],minlength=K))[A[:,0]]
N2=(d==2).sum()
print("check",100*(c[2]*v).sum()/N2, "split odd/even leaves:",[fm(bs(*excess(A,v,2,odd==o))) for o in(1,0)],"lag1",[fm(bs(*excess(A,v,1,odd==o))) for o in(1,0)],"lag3",[fm(bs(*excess(A,v,3,odd==o))) for o in(1,0)],"lag4",[fm(bs(*excess(A,v,4,odd==o))) for o in(1,0)])
def start(w):
    u=units(w)
    if u[:2]=="qo": return "qo+tall" if u[2:3] in tuple("ktpfTKPF") else "qo+other"
    if u[0] in "CS": return {"C":"ch","S":"sh"}[u[0]]
    if u[0]=="o": return "o+tall" if u[1:2] and u[1] in "ktpfTKPF" else "ol/or/o.."
    if u[0]=="a": return "a"
    if u[0]=="d": return "da" if u[1:2]=="a" else "dCh" if u[1:2] and u[1] in "CS" else "d.."
    if u[0] in "ktpfTKPF": return "tall"
    return u[0]
def end(w):
    u=units(w); return "-dy" if u.endswith("dy") else "-ain" if u.endswith("ain") else "-y" if u[-1]=="y" else "-"+u[-1]
def ln(w): return "len%d"%min(len(units(w)),7)
cnt=collections.Counter(w for s in X for w in s.w); top=[w for w,_ in cnt.most_common(40)]
def table(title,f,cl):
    a=np.array([f(x) for x,_ in W]);b=np.array([f(y) for _,y in W])
    print("\n"+title+"  same class: obs/exp at lag 1..6 | lag2 z(page boot) | lag2 odd leaves, even leaves | contribution to likeness lag 2 (points of 1.22)")
    for k in cl:
        s=((a==k)&(b==k)).astype(float); r=[]
        ms=(np.bincount(A[:,0],s,K)/np.bincount(A[:,0],minlength=K))[A[:,0]]
        for g in range(1,7): q=d==g; r.append(f"{s[q].sum()/max(.01,ms[q].sum()):.2f}")
        q=d==2;e=excess(A,s,2);t=bs(*e); oe=[f"{s[q&(odd==o)].sum():.0f}/{ms[q&(odd==o)].sum():.0f}={s[q&(odd==o)].sum()/max(.01,ms[q&(odd==o)].sum()):.2f}" for o in(1,0)]
        print(f"  {k:10s} n {sum(cnt[w] for w in cnt if f(w)==k):5d} "+" ".join(r)+f" | z {t[0]/t[3]:+.1f} | {oe[0]:16s} {oe[1]:16s} | {100*(c[2]*s*(v-mu)).sum()/N2:+.2f}")
    s=(a==b)
    print("  all same-class pairs contribute",round(100*(c[2]*s*(v-mu)).sum()/N2,2),"; different-class pairs",round(100*(c[2]*~s*(v-mu)).sum()/N2,2))
    return a,b
sc=[k for k,_ in collections.Counter(start(w) for s in X for w in s.w).most_common(14)]
a,b=table("START",start,sc); table("END",end,[k for k,_ in collections.Counter(end(w) for s in X for w in s.w).most_common(9)]); table("LENGTH (signs)",ln,["len%d"%i for i in range(1,8)])
table("WORD",lambda w:w,top)
# grid start x start obs/exp at lag1, lag2
print("\nstart x start (row first), obs/exp lag 1 // lag 2")
sc=sc[:11]
for g in(1,2):
    print("lag",g,"        "+" ".join(f"{k[:8]:>8s}" for k in sc))
    for x in sc:
        r=[]
        for y in sc:
            s=((a==x)&(b==y)).astype(float); u=((a==x)&(b==y))|((a==y)&(b==x)); u=u*(1 if x==y else .5)
            m=(np.bincount(A[:,0],u,K)/np.bincount(A[:,0],minlength=K))[A[:,0]]; r.append(s[d==g].sum()/max(.1,m[d==g].sum()))
        print(f"  {x:10s} "+" ".join(f"{z:8.2f}" for z in r))
# masks: leave out common words
print("\nLeaving out pairs that touch the k commonest words (distance kept): lag1, lag2, lag3; pairs kept")
for k in(0,1,3,5,10,20,50,100,200,500):
    t=set(w for w,_ in cnt.most_common(k)); m=np.array([x not in t and y not in t for x,y in W]); print(f"  {k:4d} covers {sum(cnt[w] for w in t)/sum(cnt.values()):.2f} "+" ".join(fm(bs(*excess(A,v,g,m))) for g in(1,2,3)),(m&(d==2)).sum())
m=np.array([x!=y for x,y in W]); print("  no identical pairs"," ".join(fm(bs(*excess(A,v,g,m))) for g in(1,2,3)))
m=np.array([cnt[x]<=3 and cnt[y]<=3 for x,y in W]); print("  both words rare (<=3 uses)"," ".join(fm(bs(*excess(A,v,g,m))) for g in(1,2,3)),(m&(d==2)).sum())
for t,l0 in(("both <=4 letters",lambda x,y:max(len(x),len(y))<=4),("both >=5 letters",lambda x,y:min(len(x),len(y))>=5),("both >=6",lambda x,y:min(len(x),len(y))>=6)):
    m=np.array([l0(x,y) for x,y in W]); print("  "+t," ".join(fm(bs(*excess(A,v,g,m))) for g in(1,2,3)),(m&(d==2)).sum())
