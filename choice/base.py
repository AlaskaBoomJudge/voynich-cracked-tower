"""Loading, hidden added-sign state, features, ridge multinomial model. See PROTOCOL.md."""
import os
for k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ.setdefault(k,"1")
import re,sys,numpy as np
from collections import Counter,defaultdict
from scipy.optimize import minimize
A="ydstop"; ST="-"+A                       # '-' = nothing added
def join(w): return w.replace("cth","T").replace("ckh","K").replace("cph","P").replace("cfh","F").replace("ch","C").replace("sh","S")
FILES={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}
ZR=open(FILES["ZL"],encoding="utf8",errors="replace").read()
META={m[1]:dict(re.findall(r"\$(\w)=(\w)",m[2])) for m in re.finditer(r"(?m)^<(f[^.>,\s]+)>\s*<!([^>]*)>",ZR)}
def clean(t):
    t=re.sub(r"<->","|",t); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","?",t); return re.sub(r"[{}']","",t)
def load(src="ZL",loc="P"):
    """pages: (name,[dict words, gap(set of word numbers that follow a drawing), top, end, id])"""
    out=[];cur=None
    for l in open(FILES[src],encoding="utf8",errors="replace"):
        m=re.match(r"<(f[^.>,\s]+)>",l)
        if m: cur=(m[1],[]); out.append(cur); prev=True; continue
        m=re.match(r"<(f[^>,]*?),[@+*=&~/!]*("+loc+r"\w*)[^>]*>\s*(.*)",l)
        if not m or cur is None: continue
        t=m[3]; top="<%>" in t or prev; end="<$>" in t; prev=end; q=[];gap=set()
        for i,s in enumerate(clean(t).split("|")):
            if i: gap.add(len(q))
            q+=[join(x) for x in re.split(r"[.,\s]+",s) if x]
        if q: cur[1].append(dict(w=q,gap=gap-{0},top=top,end=end,id=m[1],kind=m[2]))
    return [p for p in out if META.get(p[0],{}).get("H") in ("1","2","3") and (loc!="P" or sum(len(x["w"]) for x in p[1])>=30)]
def sheet(n): return (META[n].get("Q"),META[n].get("B"))
class Mid:
    """word model of mid-line words: counts backed by a sign-triple model"""
    def __init__(s,ws):
        s.c=Counter(ws); s.N=len(ws); s.a=len(s.c); s.t=[Counter() for _ in range(3)]; s.n=[Counter() for _ in range(3)]
        for w,k in s.c.items():
            x="^^"+w+"$"
            for i in range(2,len(x)):
                for o in range(3): s.t[o][x[i-o:i+1]]+=k; s.n[o][x[i-o:i]]+=k
        s.m={}
    def __call__(s,w):
        if w in s.m: return s.m[w]
        x="^^"+w+"$"; p=1.
        for i in range(2,len(x)):
            q=1/30
            for o in range(3): h=x[i-o:i]; q=(s.t[o][x[i-o:i+1]]+5*q)/(s.n[o][h]+5)
            p*=q
        s.m[w]=r=(s.c[w]+s.a*p)/(s.N+s.a); return r
ok=lambda w:len(w)>=2 and "?" not in w[:3] and w[0].isalpha()
def posterior(P,seed=0):
    """fills line['p'] = prob that the first sign was added; learned on other sheets"""
    sh=sorted({sheet(n) for n,_ in P},key=str); r=np.random.default_rng(seed); f=dict(zip(sh,r.permutation(len(sh))%5)); info=[]
    for k in range(5):
        M=Mid([w for n,L in P if f[sheet(n)]!=k for l in L if not l["top"] for w in l["w"][2:-1] if "?" not in w])
        for H in "123":
            tr=[l["w"][0] for n,L in P if f[sheet(n)]!=k and META[n]["H"]==H for l in L if not l["top"] and ok(l["w"][0])]
            lam=.3; pi=defaultdict(lambda:dict.fromkeys(A,1/6)); N=Counter(w[1] for w in tr)
            def post(w):
                if w[0] not in A or len(w)<3: return 0.
                x=lam*pi[w[1]][w[0]]*M(w[1:]); return x/(x+(1-lam)*M(w))
            c=Counter(tr)
            for _ in range(60):
                e=defaultdict(lambda:dict.fromkeys(A,0.)); t=0
                for w,n in c.items():
                    q=post(w)*n; t+=q
                    if q: e[w[1]][w[0]]+=q
                lam=t/len(tr); g={a:sum(e[x][a] for x in e)+.5 for a in A}; gs=sum(g.values()); pi=defaultdict(lambda:{a:g[a]/gs for a in A})
                for x in e: s=sum(e[x].values()); pi[x]={a:(e[x][a]+3*g[a]/gs)/(s+3) for a in A}
            info.append((H,lam))
            for n,L in P:
                if f[sheet(n)]==k and META[n]["H"]==H:
                    for l in L: l["p"]=post(l["w"][0]) if ok(l["w"][0]) and not l["top"] else 0.
    return info
def setstate(l):
    w=l["w"][0]
    if l["top"] or not ok(w): l["s"]=None; l["r"]=w; return
    cl=len(w)>2 and w[0] in A and w[1] in "CS"
    l["clean"]=cl or w[0] in "CS"; add=cl or l["p"]>.5
    l["s"]=w[0] if add else "-"; l["r"]=w[1:] if add else w
def build(src="ZL",loc="P"):
    P=load(src,loc); posterior(P)
    for _,L in P:
        for l in L: setstate(l)
    return P
FAC=["next sign","next two signs","rest of word","scribe","style","page so far","picture kind","line number","line above: sign","two above: sign","line above: last word","words above","line length","second word"]
def feats(P,soft=False,pairs=False):
    """rows (page idx, line idx, state, weight, first sign of rest) and dict factor -> list of feature dicts"""
    R=[];F={f:[] for f in FAC}
    if pairs: F["pairs"]=[]
    ml={n:max(sum(map(len,l["w"])) for l in L) for n,L in P}
    for pi,(n,L) in enumerate(P):
        me=META[n]; k=0; past=Counter(); m=0
        for i,l in enumerate(L):
            k=1 if l["top"] else k+1
            if l["s"] is not None:
                w=l["w"][0]; opts=[(l["s"],l["r"],1.)]
                if soft: opts=[("-",w,1-l["p"])]+([(w[0],w[1:],l["p"])] if l["p"]>0 else []) if not l["clean"] else opts
                a=L[i-1] if i else None; b=L[i-2] if i>1 else None
                ln={f"k{min(k,6)}":1,f"m{min(i//3,7)}":1}; 
                if l["end"]: ln["end"]=1
                up=lambda q,t:{"none":1} if q is None else {f"{t}f"+q["w"][0][0]:1,f"{t}s{q['s']}":1}
                la={} if a is None else {"l"+a["w"][-1][-1]:1,"w"+a["w"][-1]:1,"f"+a["w"][-1][0]:1}
                rest=[x for x in l["w"][1:]]; sg=sum(map(len,rest)); le={f"n{min(len(rest),12)}":1,"sg":sg/30,"fu":2*sg/ml[n]}
                se={"none":1} if not rest else {"f"+rest[0][0]:1,"w"+rest[0]:1,"l"+rest[0][-1]:1,f"n{min(len(rest[0]),8)}":1}
                pg={"p"+s:2*past[s]/(m+3) for s in ST}; pg["n"]=1/(m+1)
                for s,r,wt in opts:
                    if wt<.001: continue
                    R.append((pi,i,s,wt,r[0],l["clean"]))
                    F["next sign"].append({r[0]:1}); F["next two signs"].append({r[:2]:1})
                    d={"w"+r:1,f"n{min(len(r),9)}":1,"l"+r[-1]:1}
                    for c in set(r[1:]): d["c"+c]=1
                    F["rest of word"].append(d); F["scribe"].append({me["H"]:1}); F["style"].append({me.get("L","?"):1}); F["picture kind"].append({me.get("I","?"):1})
                    F["page so far"].append(pg); F["line number"].append(ln); F["line above: sign"].append(up(a,"")); F["two above: sign"].append(up(b,"")); F["line above: last word"].append(la)
                    wa={} if a is None else {"r"+a["r"][0]:1,"w"+a["r"]:1,"same":float(a["r"][:1]==r[0]),"same2":float(a["r"][:2]==r[:2])}
                    if a and len(a["w"])>1: wa["2"+a["w"][1][0]]=1; wa["W"+a["w"][1]]=1
                    F["words above"].append(wa); F["line length"].append(le); F["second word"].append(se)
                    if pairs:
                        x=r[0]; d={x+"H"+me["H"]:1}
                        if a: d[x+"a"+a["w"][0][0]]=1; d["H"+me["H"]+"a"+a["w"][0][0]]=1; d[x+"s"+str(a["s"])]=1
                        for s2 in ST: d[x+"p"+s2]=pg["p"+s2]
                        F["pairs"].append(d)
                past[l["s"]]+=1; m+=1
    return R,F
def mat(D,mn=12):
    c=Counter(k for d in D for k in d); V={k:i for i,k in enumerate(sorted(k for k,v in c.items() if v>=mn))}; X=np.zeros((len(D),len(V)),np.float64)
    for i,d in enumerate(D):
        for k,v in d.items():
            if k in V: X[i,V[k]]=v
    return X,V
def nll(th,X,Y,W,lam,K):
    n,d=X.shape; B=th.reshape(d+1,K); Z=X@B[:d]+B[d]; Z-=Z.max(1,keepdims=True); E=np.exp(Z); s=E.sum(1,keepdims=True); Q=E/s
    f=-(W*(np.log(Q[np.arange(n),Y]+1e-300))).sum()+lam/2*(B[:d]**2).sum()+1e-3*(B[d]**2).sum()
    G=Q*W[:,None]; G[np.arange(n),Y]-=W; g=np.vstack([X.T@G+lam*B[:d],G.sum(0)+2e-3*B[d]]); return f,g.ravel()
def fit(X,Y,W,K,lam,th=None,it=80):
    if th is None: b=np.log(np.bincount(Y,W,K)+.5); th=np.zeros((X.shape[1]+1,K)); th[-1]=b-b.mean(); th=th.ravel()
    return minimize(nll,th,(X,Y,W,lam,K),jac=True,method="L-BFGS-B",options=dict(maxiter=it,ftol=1e-5,gtol=1e-2)).x
def prob(th,X,K):
    B=th.reshape(-1,K); Z=X@B[:-1]+B[-1]; Z-=Z.max(1,keepdims=True); E=np.exp(Z); return E/E.sum(1,keepdims=True)
LAMS=(64,16,4)
def fitcv(X,Y,W,g,K,r,lams=LAMS):
    """ridge picked on whole sheets inside the learning set"""
    if X.shape[1]==0: return fit(X,Y,W,K,1.),1.
    u=np.unique(g); f=dict(zip(u,r.permutation(len(u))%3)); f=np.array([f[x] for x in g]); L=np.zeros(len(lams))
    for k in range(3):
        a=f!=k; th=None
        for j,l in enumerate(lams): th=fit(X[a],Y[a],W[a],K,l,th); L[j]-=(W[~a]*np.log(prob(th,X[~a],K)[np.arange((~a).sum()),Y[~a]])).sum()
    l=lams[int(np.argmin(L))]; return fit(X,Y,W,K,l),l
