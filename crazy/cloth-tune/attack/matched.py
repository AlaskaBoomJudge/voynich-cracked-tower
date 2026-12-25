"""Chance that keeps the habit fairly: words trade places within 5 lines (same first/last sign, same place), then further trades until each page has
its real number of neighbours that are the same word (e/i runs once) and one edit apart. Compared with the plain chance. mixed = repeats at more than one distance (not a doubled piece)."""
import sys,time,functools
from tune_atk import *
import tunes
sq=functools.lru_cache(None)(lambda w:re.sub(r"(e|i)\1+",r"\1",w))
@functools.lru_cache(None)
def like(a,b): 
    a=sq(a);b=sq(b)
    return (1,0) if a==b else (0,0) if abs(len(a)-len(b))>1 or min(len(a),len(b))<3 else (0,int(ed(a,b)==1))
def cnt(L):
    a=b=0
    for l in L:
        for x,y in zip(l,l[1:]): u=like(x,y);a+=u[0];b+=u[1]
    return a,b
def matched(P,r,miss):
    out=[]
    for p in P:
        t=cnt(p["L"]);L=[list(l) for l in p["L"]];g=defaultdict(list);ph=r.randrange(5)
        for i,l in enumerate(L):
            for j,w in enumerate(l): g[w[0],w[-1],j==0,j==len(l)-1,p["top"][i],(i+ph)//5].append((i,j))
        g=[v for v in g.values() if len(v)>1]
        for v in g:
            w=[L[i][j] for i,j in v];r.shuffle(w)
            for (i,j),x in zip(v,w): L[i][j]=x
        a,b=cnt(L);wt=[len(v) for v in g];cum=np.cumsum(wt).tolist() if g else []
        for _ in range(6000):
            c=2*abs(a-t[0])+abs(b-t[1])
            if c==0 or not g: break
            v=r.choices(g,cum_weights=cum)[0];(i,j),(k,m)=r.sample(v,2)
            if L[i][j]==L[k][m]: continue
            R_={i,k};o=cnt([L[q] for q in R_]);L[i][j],L[k][m]=L[k][m],L[i][j];n=cnt([L[q] for q in R_]);A=a+n[0]-o[0];B=b+n[1]-o[1]
            if 2*abs(A-t[0])+abs(B-t[1])<=c: a,b=A,B
            else: L[i][j],L[k][m]=L[k][m],L[i][j]
        miss.append(abs(a-t[0])+abs(b-t[1]));out.append({**p,"L":L})
    return out
def go(n,P,B,plain=True):
    O=score(P).sum(0).reshape(6,2);O=np.c_[O.sum(1),O]
    for nm in(("plain","matched") if plain else ("matched",)):
        r=random.Random(5);miss=[];X=[]
        for _ in range(B): x=score(swap(P,r,5) if nm=="plain" else matched(P,r,miss)).sum(0).reshape(6,2);X.append(np.c_[x.sum(1),x])
        X=np.array(X);Y=np.sqrt(X);m=Y.mean(0);s=Y.std(0)+.05;z=(np.sqrt(O)-m)/s;M=((Y-m)/s).max(1);p=(1+(M>=z.max(0)).sum(0))/(B+1)
        print(f"{n:34s} {nm:8s} p all {p[0]:.4f} one-dist {p[1]:.4f} mixed {p[2]:.4f} | ratio all "+" ".join(f"{O[j,0]/max(X[:,j,0].mean(),.5):.2f}({z[j,0]:+.1f})" for j in range(6))+" | mixed "+" ".join(f"{O[j,2]/max(X[:,j,2].mean(),.5):.2f}({z[j,2]:+.1f})" for j in range(6))+(f" | unmatched neighbours per copy {sum(miss)/B:.1f}" if miss else "")+f" [{time.time()-t0:.0f}s]",flush=True)
t0=time.time()
c=lambda P:[dict(p,L=p["lines"],end=[0]*len(p["lines"])) for p in P];un=lambda P:[dict(p,lines=p["L"]) for p in P]
if __name__=="__main__":
    if sys.argv[1]=="p":
        r=random.Random(int(sys.argv[3]));h=sys.argv[2];V=voy("ZL",h)
        for i in range(3): go(f"scribe {h} habit fake #{i}",swap(V,r,5),60,False)
        for q in(.05,.1): go(f"scribe {h} habit fake, {q:.0%} tune",c(tunes.mixed(un(swap(V,r,5)),q,r)),60,False)
    else: go(f"{sys.argv[2]} scribe {sys.argv[1]}",voy(sys.argv[2],sys.argv[1]),int(sys.argv[3]))
