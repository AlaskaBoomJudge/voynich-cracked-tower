"""brackets without any chance case: lowest unmatched share over ALL pairs of disjoint kinds, any frequency ratio up to 3, three scopes, own matcher.
A bracket pair with 1 in 10 lost leaves under 20 in 100."""
from base import *
import sys
def tokens(L,scope,charlevel=False):
    """dict kind -> list of (scope id, position)"""
    D=defaultdict(list);sid=0;prev=None;t=0
    for i,l in enumerate(L):
        k=(l["par"] if scope=="paragraph" else l["page"] if scope=="page" else i)
        for x in l["w"]:
            t+=1
            if not x: continue
            if charlevel:
                for q,ch in enumerate(x): D["sign "+ch].append((k,t*20+q,t))
            else:
                for f in {"st "+x[:1],"st "+x[:2],"en "+x[-1:],"en "+x[-2:],"wd "+x}: D[f].append((k,t*20,t))
                for ch in x: D["sign "+ch].append((k,t*20,t))
    return {k:v for k,v in D.items() if len(v)>=40}
def low(L,scope,charlevel=False,ratio=3,top=3):
    D=tokens(L,scope,charlevel);ks=sorted(D);ids={};
    for v in D.values():
        for a in v: ids.setdefault(a[0],len(ids))
    A={k:np.array([(ids[a[0]],a[1],a[2]) for a in v]) for k,v in D.items()}; W={k:set(A[k][:,2]) for k in ks}; r=[]
    for a in ks:
        for b in ks:
            if a==b: continue
            n,m=len(A[a]),len(A[b])
            if max(n,m)>ratio*min(n,m): continue
            if not charlevel and len(W[a]&W[b])>.02*min(len(W[a]),len(W[b])): continue
            s=np.r_[A[a][:,0],A[b][:,0]];p=np.r_[A[a][:,1],A[b][:,1]];d=np.r_[np.ones(n,int),-np.ones(m,int)];o=np.lexsort((-d,p,s));s=s[o];d=d[o]
            c=np.cumsum(d);st=np.r_[True,s[1:]!=s[:-1]];base=np.maximum.accumulate(np.where(st,np.arange(len(s)),0));c=c-(np.r_[0,c][base]);e=np.where(np.r_[st[1:],True])[0];g=np.cumsum(st)-1
            mn=np.minimum(0,np.minimum.reduceat(c,np.where(st)[0]));r.append(((c[e]-2*mn).sum()/(n+m),a,b,n,m))
    r.sort();return len(r),r[:top]
if __name__=="__main__":
    def nest(L,rate,seed=0,sc=5):
        """nested XX .. YY put into a word-shuffled Voynich, everything closed in its paragraph"""
        r=np.random.default_rng(seed);w=flat(L);r.shuffle(w);it=iter(w*2);n=Counter();o=[]
        for l in L:n[l["par"]]+=len(l["w"])
        cur=None
        for l in L:
            if l["par"]!=cur:cur=l["par"];left=n[cur];d=0
            q=[]
            for _ in l["w"]:
                if left<=d:q.append("7");d-=1
                elif d<sc and left>d+2 and r.random()<rate:q.append("4");d+=1
                elif d and r.random()<rate*.7:q.append("7");d-=1
                else:q.append(next(it))
                left-=1
            o.append(dict(l,w=q))
        return o
    J=[("planted 5% in shuffled Voynich 1",nest(load(Z,"1"),.05)),("planted 0.5%",nest(load(Z,"1"),.005))]+[(f"{n} {h}",load(f,h)) for n,f in(("ZL",Z),("IT",I)) for h in("1","2","3","23")]
    for n,L in J:
        for sc in("line","paragraph","page"):
            for cl in(False,True):
                N,r=low(L,sc,cl);print(f"{n:34s} {sc:9s} {'inside words too' if cl else 'word by word':16s} {N:6d} pairs | "+"; ".join(f"{a}..{b} ({c},{d}) {x:.2f}" for x,a,b,c,d in r),flush=True)
