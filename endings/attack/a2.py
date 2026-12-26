from lib import *
import sys
def free(b,g):
    C=np.zeros((g.max()+1,b.max()+1)); np.add.at(C,(g,b),1); n=C.sum(1); return float((n-(C**2).sum(1)/n).sum()/len(b))
def H(x): p=np.bincount(x)/len(x); p=p[p>0]; return -(p*np.log2(p)).sum()
def plant(a,b,g,lr,rng,sweeps=60):
    """swap second endings inside their trading groups until they follow the odds table lr"""
    b=shuffle(b,g,rng); n=len(b)
    for _ in range(sweeps):
        o=np.lexsort((rng.random(n),g)); i,j=o[:-1][::2],o[1:][::2]; k=g[i[:len(j)]]==g[j]; i,j=i[:len(j)][k],j[k]; d=lr[a[i],b[j]]+lr[a[j],b[i]]-lr[a[i],b[i]]-lr[a[j],b[j]]; y=np.log(rng.random(len(i)))<d; i,j=i[y],j[y]; b[i],b[j]=b[j].copy(),b[i].copy()
    return b
def setup(T,ctrl,end=last(2),keep=None):
    P=pairs(T,1,keep); t,a,b=code(P,end); return t,a,b,ids(map(CT[ctrl],P)),ids(x["pg"] for x in P)
def rule(a,b,g,pg,f,rng):
    """a share f of all pairs tries to obey: this ending asks for that ending (random fixed rule); swaps stay in the trading group"""
    b=shuffle(b,g,rng); want=np.r_[rng.permutation(12),rng.integers(0,12,14)][:26]; pool=defaultdict(lambda:defaultdict(list)); lock=np.zeros(len(b),bool)
    for i in rng.permutation(len(b)): pool[g[i]][b[i]].append(i)
    got=0
    for i in np.flatnonzero(rng.random(len(b))<f):
        w=want[a[i]]
        if lock[i]: continue
        if b[i]!=w:
            q=pool[g[i]][w]; j=None
            while q:
                c=q.pop()
                if b[c]==w and not lock[c]: j=c;break
            if j is None: continue
            b[i],b[j]=b[j],b[i]; pool[g[i]][b[j]].append(j)
        lock[i]=True; got+=1
    return b,got/len(b)
if __name__=="__main__":
    rng=np.random.default_rng(3); L=["Latin herbal","Latin medicine","Italian","Castilian","German","Voynich","A","B","skribe","Naibbe"]
    print("ENDING UNCERTAINTY AND WHAT THE CONTROL LEAVES\nbits of uncertainty per ending | chance that a trade changes the ending, by control | score same+different by control")
    D={}
    for n in L:
        T=load(n); s=f"{n:15s} H {H(setup(T,'none')[2]):.2f} |"; r=""
        for c in("place","start1","start2","start3"):
            t,a,b,g,pg=setup(T,c); D[n,c]=(t,a,b,g,pg); q=core(t,a,b,g,pg); D[n,c,"s"]=q; fr=free(b,g); s+=f" {c} {fr:.2f}"; r+=f" {c} {q['same']:.1f}+{q['diff']:.1f} (per free ending {(q['same']+q['diff'])/fr:.0f})"
        print(s+" |"+r,flush=True)
    print("\nSTRENGTH TRANSPLANT: endings trade places inside their own groups until they follow the odds table of the language.\nWhat would the text score if its endings agreed as strongly as in that language?")
    for c in("start1","start2"):
        for src in("Latin herbal","Italian","German"):
            q=D[src,c,"s"]; lr=np.log((q["O"]+2)/(q["X"]+2)); 
            for n in(src,"Voynich","A","B","skribe"):
                t,a,b,g,pg=D[n,c]; o=[]
                for k in range(4):
                    p=np.arange(26); p2=p.copy()
                    if k: p[:25]=rng.permutation(25); p2[:25]=p[:25] if k<3 else rng.permutation(25)
                    if n==src and k: break
                    m=lr[np.ix_(p,p2)] if n!=src else lr; z=core(t,a,plant(a,b,g,m,rng),g,pg,R=25,splits=6); o.append(z["same"]+z["diff"])
                q0=D[n,c,"s"]; print(f"{c} table of {src:13s} put into {n:13s}: total {np.mean(o):6.1f} (runs {' '.join('%.0f'%x for x in o)}) ; real total {q0['same']+q0['diff']:.1f}",flush=True)
    print("\nPLANTED RULE: this ending asks for that ending, in a share of all pairs; total score")
    for n in("Latin herbal","Voynich","A","B"):
        for c in("start1","start2"):
            t,a,b,g,pg=D[n,c]; s=f"{n:13s} {c}: real {D[n,c,'s']['same']+D[n,c,'s']['diff']:.1f};"
            for f in(.02,.05,.1,.2,.3):
                o=[];h=[]
                for k in range(3): y,got=rule(a,b,g,pg,f,rng); z=core(t,a,y,g,pg,R=25,splits=6); o.append(z["same"]+z["diff"]); h.append(got)
                s+=f" {f:.0%}(done {np.mean(h):.1%}) {np.mean(o):.1f}"
            print(s,flush=True)
