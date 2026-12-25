import sys,json; sys.path.insert(0,"weirdpages"); import core; from core import *
from own import grp,LAB,TEN,rk
P,dull=load("ZL"); B=Book(P); nm=B.names; ix={n:i for i,n in enumerate(nm)}; N=len(nm); T={t["page"]:t for t in json.load(open("weirdpages/pages.json"))}
rng=np.random.default_rng(3)
print("peer pages of f76r:",[n for n in nm if B.G[ix[n]]=="2TC"]); print("true peers per group",Counter(B.G))
# T3 text only, other seed
O={m:B.score(m,200,7) for m in("whole","peers")}; Q={m:final(O[m]) for m in O}; full=sum(tot(Q[m][0]) for m in O)/2; txt=sum(tot(Q[m][0],True) for m in O)/2
print("repeat with new seed: top",[nm[i] for i in np.argsort(-full)[:12]]); r=rk(txt); print("text only ranks",{n:int(r[ix[n]]) for n in TEN},"top",[nm[i] for i in np.argsort(-txt)[:12]])
# T4
C1=json.load(open("weirdpages/compare1.json")); v=np.array(C1["VOYNICH"]["vscale"]); D=np.array([C1[k]["vscale"] for k in C1 if k.startswith("drift")]); ok=v>D.max(0)
print("pages above all 12 own drift copies",ok.sum(),"of",N,"| among pages ranked 30-207:",np.mean([ok[ix[n]] for n in nm if T[n]["rank"]>30]).round(2),"| drift copy v the other 11:",np.mean([(D[k]>np.delete(D,k,0).max(0)).mean() for k in range(12)]).round(3))
print(" same after matching the middle page of each fake to the Voynich's:",(v>(D-np.median(D,1)[:,None]+np.median(v)).max(0)).sum(),{n:bool((v>(D-np.median(D,1)[:,None]+np.median(v)).max(0))[ix[n]]) for n in TEN})
# T7 page by page
e=O["peers"]["spell"]; z=(e[:,0]-e[:,1])/e[:,2]; print("spelling above 95% of random pages (z>1.7):",(z>1.7).mean().round(2),"z<1.7 pages",[nm[i] for i in np.where(z<=1.7)[0]][:40])
x=Book(drift(P,rng),nm).score("peers",60,1)["spell"]; zz=(x[:,0]-x[:,1])/x[:,2]; print(" same in a drift book",(zz>1.7).mean().round(2)); w=O["peers"]["words"]; print(" word choice",((w[:,0]-w[:,1])/w[:,2]>1.7).mean().round(2))
# T5 power of the top-ten score
real=np.array([g not in("3x","1x") for g in B.G]); size=np.array([sum(len(l[0]) for l in L) for _,L in P])
ini="CSoqdykltarsnmie"; per=dict(zip(ini,rng.permutation(list(ini))))
def sc(Q): 
    b=Book(Q,nm); M=[final(b.score(m,40,3))[0] for m in("whole","peers")]; p=tot(M[1],True)[real]; return np.sort(p)[-10:].mean(),np.sort(((tot(M[0],True)+tot(M[1],True))/2)[real])[-10:].mean(),tot(M[1],True)
print("as is: top ten (peers; both)",*np.round(sc(P)[:2],2))
big=np.array([i for i in range(N) if size[i]>=80 and B.G[i] in("1H","1P","2H","2B","3S")])
for kind in("100% swapped","half the signs renamed","all signs renamed"):
    for k in(10,40):
        T_=set(rng.choice(big,k,replace=False)); Q_=[]
        for i,(n,L) in enumerate(P):
            if i in T_:
                if kind[0]=="1":
                    j=rng.choice([a for a in big if B.G[a]!=B.G[i]]); src=[w for q,(_,L2) in enumerate(P) if B.G[q]==B.G[j] for l in L2 for w in l[0]]; L=[([src[rng.integers(len(src))] for _ in l[0]],l[1],l[2]) for l in L]
                else: L=[(["".join(per.get(c,c) if kind[0]=="a" or c in ini[:8] else c for c in w) for w in l[0]],l[1],l[2]) for l in L]
            Q_.append((n,L))
        a,b,s=sc(Q_); print(f"{k} pages, {kind}: top ten {a:.2f}; {b:.2f}; planted in top {k}:",np.isin(np.argsort(-s)[:k],list(T_)).sum(),flush=True)
# T6
def trait(vals,lab):
    d=np.array([max(Counter(vals[i] for i in rng.choice(N,10,replace=False)).values()) for _ in range(10000)]); need=next((k for k in range(1,11) if 2*(d>=k).mean()<.005),None); print(" ",lab,"needs",need,"of 10 for p<0.005; usual",d.mean().round(1))
print("shared trait: count needed"); [trait([str(meta[n].get(a)) for n in nm],l) for a,l in(("H","scribe"),("L","style"),("I","picture kind"),("Q","quire"))]
late=np.array([B.G[i]=="1H" and i>=ix["f87r"] for i in range(N)]); small=np.array([g in("2TC","3x","4","5","3H") for g in B.G]); sP=tot(Q["peers"][0]); t10=np.argsort(-sP)[:10]
from math import comb as c_
hyp=lambda k,K:sum(c_(K,j)*c_(N-K,10-j) for j in range(k,11))/c_(N,10)
for lab,m in(("late scribe 1 plants",late),("groups with under 12 peers or no true peers",small),("either",late|small)): print(" same-kind top ten:",lab,m[t10].sum(),"of 10; whole book",m.sum(),"of",N,"p %.5f"%hyp(m[t10].sum(),m.sum()),"| survivors",m[[ix[n] for n in TEN]].sum(),"p %.4f"%hyp(m[[ix[n] for n in TEN]].sum(),m.sum()))
# T8
un=lambda w:w.replace("T","cth").replace("K","ckh").replace("C","ch").replace("S","sh")
W={n:[w for l in L for w in l[0] if "?" not in w] for n,L in P}
def cnt(n,f,peers): a=sum(map(f,W[n])); b=[w for p in peers if p!=n for w in W[p]]; return a,round(sum(map(f,b))/len(b)*len(W[n]),1)
A=[n for n in nm if meta[n].get("L")=="A"]; G=lambda g:[n for n in nm if B.G[ix[n]]==g]; S3=[n for n in nm if meta[n].get("H")=="3"]
al=lambda w:w.count("al"); ed=lambda w:w.count("ed"); ly=lambda w:w.count("ly")
print("f76r shedy",cnt("f76r",lambda w:un(w)=="shedy",G("2TC")),"v baths",cnt("f76r",lambda w:un(w)=="shedy",G("2B")),"chedy",cnt("f76r",lambda w:un(w)=="chedy",G("2TC")))
for l,g in(("scribe 3",S3),("style A",A)): print("f58r v",l,"al",cnt("f58r",al,g),"ed",cnt("f58r",ed,g),"ly",cnt("f58r",ly,g))
print("f70r2 al",cnt("f70r2",al,G("4")),"f33v dy",cnt("f33v",lambda w:w=="dy",G("2H")),"f116r ain",cnt("f116r",lambda w:w=="ain",G("3S")),"ii",cnt("f116r",lambda w:w.count("ii"),G("3S")),"f105v ii",cnt("f105v",lambda w:w.count("ii"),G("3S")),"ir",cnt("f105v",lambda w:w.count("ir"),G("3S")),"f93r s",cnt("f93r",lambda w:w=="s",G("1H")),"f90r1 n",cnt("f90r1",lambda w:w[-1]=="n",G("1H")),"f24r m",cnt("f24r",lambda w:w[-1]=="m",G("1H")))
print("f24r m words",[un(w) for w in W["f24r"] if w[-1]=="m"]); o=Counter(w for n in W for w in set(W[n])); print("only-here share, tokens",{n:round(np.mean([o[w]==1 for w in W[n]]),2) for n in("f58r","f96v")})
# best single word on ordinary pages: how special is "x v y"?
def best(n):
    p=[m for m in nm if m!=n and B.G[ix[m]]==B.G[ix[n]]]
    if len(p)<8: return None
    b=Counter(w for m in p for w in W[m]); s=sum(b.values()); me=Counter(W[n]); return max(((c-(b[w]+.5)/s*len(W[n]))/np.sqrt((b[w]+.5)/s*len(W[n])),un(w),c,round(b[w]/s*len(W[n]),1)) for w,c in me.items() if c>=4 ) if any(c>=4 for c in me.values()) else None
X=[(n,best(n)) for n in nm]; X=[(n,b) for n,b in X if b]; X.sort(key=lambda a:-a[1][0]); print("pages with a word used 4+ times and at 4 times its expected count:",sum(b[2]>=4*b[3] for _,b in X),"of",len(X)); print("examples among pages ranked below 60:",[(n,b[1:]) for n,b in X if T[n]["rank"]>60][:10])
