"""Own held-out fits: WHETHER and WHICH, clean and other definitions, each scribe apart. python fit.py SRC"""
from lib import *
import sys
from scipy.optimize import minimize
from scipy.special import log_softmax
def design(D,tr,mn):
    c=Counter(k for i in tr for k in D[i]); V={k:j for j,k in enumerate(k for k,v in c.items() if v>=mn)}   # vocabulary from learning sheets only
    X=np.zeros((len(D),len(V)+1)); X[:,-1]=1
    for i,d in enumerate(D):
        for k,v in d.items():
            if k in V: X[i,V[k]]=v
    return X
def train(X,y,K,lam):
    n,d=X.shape; Y=np.eye(K)[y]; pen=np.full((d,1),lam); pen[-1]=1e-3
    def f(t):
        B=t.reshape(d,K); L=log_softmax(X@B,1); return -(L*Y).sum()+(pen*B*B).sum()/2,(X.T@(np.exp(L)-Y)+pen*B).ravel()
    return minimize(f,np.zeros(d*K),jac=True,method="L-BFGS-B",options=dict(maxiter=120)).x.reshape(d,K)
def cv(D,y,g,K,seeds=(0,1,2,3),mn=8,lams=(4,16,64)):
    u=np.unique(g); out=np.zeros(len(y))
    for s in seeds:
        r=np.random.default_rng(1000+s); f=dict(zip(u,r.permutation(len(u))%6)); f=np.array([f[x] for x in g])
        for k in range(6):
            te=np.flatnonzero(f==k); tr=np.flatnonzero(f!=k)
            if not len(te): continue
            X=design(D,tr,mn); val=(k+1)%6; a=tr[f[tr]!=val]; b=tr[f[tr]==val]
            if X.shape[1]==1: l=1
            else:
                sc=[]
                for l in lams: B=train(X[a],y[a],K,l); sc.append(-log_softmax(X[b]@B,1)[np.arange(len(b)),y[b]].sum())
                l=lams[int(np.argmin(sc))]
            B=train(X[tr],y[tr],K,l); out[te]-=log_softmax(X[te]@B,1)[np.arange(len(te)),y[te]]/np.log(2)/len(seeds)
    return out
def ci(v,g,n=2000):
    u,i=np.unique(g,return_inverse=True); a=np.bincount(i,v); b=np.bincount(i); r=np.random.default_rng(5).integers(len(u),size=(n,len(u))); q=a[r].sum(1)/b[r].sum(1); return "%+.3f [%+.3f, %+.3f]"%(v.mean(),*np.percentile(q,[2.5,97.5]))
def prep(src):
    Q=lines(src); mid=defaultdict(Counter)
    for l in Q:
        if not l["first"]: mid[l["sheet"]].update(l["w"][2:-1])
    al=sum(mid.values(),Counter()); 
    return Q,mid,al
def state(l,rule,mid,al):
    if l["first"]: return "^"
    w=l["w"][0]
    if rule=="clean":
        c=core(w); return c[0] if c else w[0]
    if rule=="wide": return w[0] if w[0] in A and len(w)>2 else "-"
    if rule=="strict": m=al-mid[l["sheet"]] if False else None; k=lambda x:al[x]-mid[l["sheet"]][x]; return w[0] if w[0] in A and len(w)>2 and k(w[1:])>k(w) else "-"
def feats(l,r,seen):
    u=l["up"]; o={}
    o["rest"]={"1"+r[0]:1,"2"+r[:2]:1,"w"+r:1,"L%d"%min(len(r),8):1,"e"+r[-1]:1,**{"c"+c:1 for c in r[1:]}}
    f=u["w"][0][0] if u else "^"; o["above"]={"f"+f:1,"F" + ("top" if u and u["first"] else "ord"):1}
    n=sum(seen.values()); o["page"]={"p"+k:2*seen[k]/(n+3) for k in "-"+A}
    o["scribe"]={"H"+l["H"]:1,"I"+l["I"]:1,"S"+l["L"]:1}
    o["cross"]={f+"|"+r[0]:1,f+"|"+l["H"]:1,r[:2]+"|"+l["H"]:1,r[0]+"|"+l["H"]:1,"^2"+r[:3]:1}
    return o
if __name__=="__main__":
    src=sys.argv[1]; Q,mid,al=prep(src); ST="-"+A
    for rule in ("clean","wide","strict"):
        seen=defaultdict(Counter); R=[]
        for l in Q:
            w=l["w"][0]; good=not l["first"] and len(w)>1 and "?" not in w[:3] and w[0].isalpha()
            if not good: continue
            if rule=="clean" and not core(w): seen[l["pg"]][w[0] if w[0] in A else "-"]+=1; continue
            s=state(l,rule,mid,al); r=w if s=="-" else w[1:]; R.append((l,s,feats(l,r,seen[l["pg"]]))); seen[l["pg"]][s]+=1
        print(f"\n{src} rule {rule}: {len(R)} lines, {sum(x[1]!='-' for x in R)} signs",flush=True)
        for H in (("123","1","2","3") if rule=="clean" else ("123",)):
            for q in ("WHETHER","WHICH"):
                T=[x for x in R if x[0]["H"] in H and (q=="WHETHER" or x[1]!="-")]; y=np.array([int(x[1]!="-") if q=="WHETHER" else A.index(x[1]) for x in T]); g=np.array([x[0]["sheet"] for x in T]); K=2 if q=="WHETHER" else 6
                mk=lambda ks:[{k:v for z in ks for k,v in x[2][z].items()} for x in T]
                b=cv(mk([]),y,g,K); F={k:cv(mk(k.split("+")),y,g,K) for k in ("rest","above","page","scribe","rest+above+page+scribe","rest+above+page+scribe+cross")}
                print(f"  scribe {H} {q} n {len(y)} start {b.mean():.3f}; left with all {ci(F['rest+above+page+scribe'],g)}, with crossings {F['rest+above+page+scribe+cross'].mean():.3f}; saved: "+"; ".join(f"{k} {ci(b-v,g)}" for k,v in F.items() if "cross" not in k),flush=True)
                if rule=="clean" and q=="WHETHER" and H=="123":
                    # is it only the mid-line vocabulary? log ratio of (sign + rest) to (rest) inside lines, other sheets
                    def lr(x):
                        l=x[0]; r=x[2]["rest"]; r=[k[1:] for k in r if k[0]=="w"][0]; k=lambda z:al[z]-mid[l["sheet"]][z]; return {"lr":float(np.log((sum(k(a+r) for a in A)+.3)/(k(r)+2)))}
                    v=[lr(x) for x in T]; m=cv(v,y,g,2); both=cv([{**a,**b_} for a,b_ in zip(v,mk(["rest"]))],y,g,2); print("     inside-line vocabulary alone saves",ci(b-m,g),"; rest adds on top",ci(m-both,g))
        if rule=="clean":
            t=Counter((x[1]!="-",[k[1:] for k in x[2]["rest"] if k[0]=="2"][0]) for x in R); print("  share with a sign by next two:",{k:f"{100*t[True,k]/(t[True,k]+t[False,k]):.0f}% of {t[True,k]+t[False,k]}" for k in sorted({k for _,k in t}) if t[True,k]+t[False,k]>=20})
            # sign above -> which sign: shuffle signs among signed clean lines of the same page
            rng=np.random.default_rng(1); T=[(x[0]["pg"],x[0]["up"]["w"][0][0],x[1],x[0]["H"]) for x in R if x[0]["up"]]
            for H in ("123","1","2","3"):
                for nm,TT in (("same sign as above, signed lines only",[t for t in T if t[2]!="-" and t[3] in H]),("no sign added when q is above",[t for t in T if t[3] in H])):
                    st=(lambda t,s:t[1]==s) if "same" in nm else (lambda t,s:t[1]=="q" and s=="-"); by=defaultdict(list); [by[t[0]].append(t) for t in TT]; ob=sum(st(t,t[2]) for t in TT); sh=[]
                    for _ in range(2000): sh.append(sum(st(t,s) for v in by.values() for t,s in zip(v,rng.permutation([z[2] for z in v]))))
                    print(f"  scribe {H} {nm}: {ob}, shuffled in page {np.mean(sh):.1f}, z {(ob-np.mean(sh))/np.std(sh):+.1f}")
    # no hidden state at all: first sign of the word given the rest of the word
    T=[l for l in Q if not l["first"] and len(l["w"][0])>1 and "?" not in l["w"][0][:3] and l["w"][0][0].isalpha()]; V=[c for c,n in Counter(l["w"][0][0] for l in T).items() if n>=15]; y=np.array([V.index(l["w"][0][0]) if l["w"][0][0] in V else len(V) for l in T]); g=np.array([l["sheet"] for l in T]); F=[feats(l,l["w"][0][1:],Counter()) for l in T]; D=lambda ks:[{k:v for z in ks for k,v in x[z].items()} for x in F]
    b=cv(D([]),y,g,len(V)+1,seeds=(0,)); a=cv(D(["rest","above","scribe"]),y,g,len(V)+1,seeds=(0,)); q=np.array([l["w"][0][0] in A for l in T])
    print(f"\n{src} no hidden state: first sign given the rest, {len(T)} lines: start {b.mean():.3f}, left {ci(a,g)}, total {a.sum():.0f} bits; the rows starting y d s t o p: {a[q].mean():.3f} over {q.sum()}")
