"""Are words at drawings line-end/line-start words, mid-line words, a mixture, or a third kind? usage: kinds.py practice|voynich"""
import sys
from base2 import *
from practice2 import sham
LT=lambda w:"+y" if endcore(w)!=w else ("m/g" if w[-1] in "mg" else w[-1] if w[-1] in "ynrlosd" else "other")
def RTY(w):
    a,c=split(w); g=c[0] in "ktpf"; h=c[0] in "CSKTPF"; return a+("|tall" if g else "|bench" if h else "|a" if c[0]=="a" else "|e" if c[0]=="e" else "|"+(w[0] if w[0] in "sdlroyq" else "other"))
def tabs(R,sc,side):
    P=[p for p in pairs(R) if p[2] in sc]; g=[p for p in P if p[3]=="g" and not p[7]]; pgs={p[0] for p in g}; o=[p for p in P if p[3]=="o" and not p[7] and p[0] in pgs]
    f=LT if side=="before" else RTY; k=8 if side=="before" else 9
    c=Counter((p[5],p[6]) for p in g); d=Counter((p[5],p[6]) for p in o)
    G=Counter(f(p[k]) for p in g); M=defaultdict(float)
    for p in o: M[f(p[k])]+=c[(p[5],p[6])]/d[(p[5],p[6])]
    X=[x for x in R if x["h"] in sc and not x["top"] and x["page"] in pgs]; nx=[X[i+1]["par"]==X[i]["par"] if i+1<len(X) else False for i in range(len(X))]
    L=Counter(f(x["w"][-1]) for x,z in zip(X,nx) if z and x["w"][-1]) if side=="before" else Counter(f(x["w"][0]) for x in X if x["w"][0])
    ks=sorted(set(G)|set(M)|set(L),key=lambda z:-G[z]); t=lambda C:np.array([float(C[z]) for z in ks]); return ks,t(G),t(M),t(L),len(o)
def fit(G,M,L):
    m=(M+.5)/(M+.5).sum();e=(L+.5)/(L+.5).sum(); la=np.linspace(0,1,101); ll=[(G*np.log(a*e+(1-a)*m)).sum() for a in la]; j=int(np.argmax(ll)); q=la[j]*e+(1-la[j])*m; g=G/G.sum()
    return la[j],2*np.where(G>0,G*np.log(np.maximum(g,1e-12)/q),0).sum(),q,m,e
def misfit(G,M,L,no,r,K=300):
    a,s,q,m,e=fit(G,M,L); n=int(G.sum()); N=[fit(r.multinomial(n,a*e+(1-a)*m).astype(float),r.multinomial(no,m)*M.sum()/no,r.multinomial(int(L.sum()),e).astype(float))[1] for _ in range(K)]; return a,s,np.mean(N),np.std(N)
def show(R,sc,side,r): ks,G,M,L,no=tabs(R,sc,side); return misfit(G,M,L,no,r)
if __name__=="__main__":
    if sys.argv[1]=="practice":
        R0=read("ZL")
        for sc in("1","23"):
            R=[x for x in R0 if x["h"] in sc];P=pairs(R)
            for lam in(0,.5,1):
                for side in("before","after"):
                    O=[]
                    for k in range(40):
                        r=np.random.default_rng(k+1);S=[dict(x,w=list(x["w"])) for x in sham(R,r,P,sc)]
                        pool=defaultdict(list)
                        for i,x in enumerate(S):
                            if x["top"]: continue
                            w=x["w"][-1] if side=="before" else x["w"][0]
                            if w and not(side=="before" and not(i+1<len(S) and S[i+1]["par"]==x["par"])): pool[x["page"]].append(w)
                        for x in S:
                            for i,z in enumerate(x["sep"]):
                                if z=="|" and r.random()<lam and pool[x["page"]]:
                                    j=i if side=="before" else i+1
                                    if 0<j<len(x["w"])-1: x["w"][j]=pool[x["page"]][r.integers(len(pool[x["page"]]))]
                        O.append(show(S,sc,side,r))
                    O=np.array(O);z=(O[:,1]-O[:,2])/O[:,3];q=np.percentile(O[:,0],[5,50,95]);print(f"scribe {sc} {side:6s} planted share of line-edge words {lam:.1f}: found {q[1]:.2f} ({q[0]:.2f} to {q[2]:.2f}); misfit/chance {np.mean(O[:,1]/O[:,2]):.2f}, highest in 40 runs {np.max(O[:,1]/O[:,2]):.2f}",flush=True)
    else:
        for src in FILES:
            R=read(src)
            for sc in("1","2","3","23"):
                for side in("before","after"):
                    ks,G,M,L,no=tabs(R,sc,side); a,s,mu,sd=misfit(G,M,L,no,np.random.default_rng(0)); print(f"\n{src} scribe {sc}, word {side} the drawing (later lines, {int(G.sum())}): best mixture {100*a:.0f}% line-edge; misfit/chance {s/mu:.2f}")
                    print("   kind: at drawing % / mid-line same place % / line "+("end" if side=="before" else "start")+" %"); print("   "+"; ".join(f"{k} {100*g/G.sum():.0f}/{100*m/M.sum():.0f}/{100*l/L.sum():.0f}" for k,g,m,l in zip(ks,G,M,L) if max(g/G.sum(),m/M.sum(),l/L.sum())>.03))
