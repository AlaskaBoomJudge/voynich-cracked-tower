import sys,re,math,collections,functools,itertools
import numpy as np
ROOT="PROJECT"
sys.path.insert(0,ROOT+"/drawings")
import common, undo
units=undo.units
@functools.lru_cache(None)
def like(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,d[0]=d[0],i
        for j,y in enumerate(b,1): p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(x!=y))
    return 1-d[-1]/max(len(a),len(b))
class St: pass
def stretches(name="ZL",lang=None,join=False,minpage=40,raw=False):
    """same selection as rows(): inner words, cut at unreadable words and words beside drawings. Keeps outside neighbours.
    seps: '.' or ',' before each word"""
    # reparse to recover comma/period
    U=collections.OrderedDict()
    for l in common.read(name,join):
        if lang and l["lang"]!=lang: continue
        k=len(l["segs"]); row=[(w if common.ok(w) else None,(i==0 and si>0) or (i==len(s)-1 and si<k-1)) for si,s in enumerate(l["segs"]) for i,w in enumerate(s)]
        U.setdefault(l["page"],[]).append((l,row))
    out=[]
    for pg,L in U.items():
        if sum(1 for _,r in L for w,_ in r if w)<80: continue
        S=[]
        for l,r in L:
            r2=r[1:-1]+[(None,True)]; cur=[];st=None
            for j,(w,b) in enumerate(r2):
                if w is None or b:
                    if len(cur)>1:
                        s=St(); s.w=cur; s.page=pg; s.lang=l["lang"]; s.pos=st+1; s.nline=len(r); s.n=l["n"]
                        s.left=r[st][0] or "?"          # word before the stretch in the line
                        s.right=(r[j+1][0] or "?") if j+1<len(r) else "?"
                        s.leaf=int(re.match(r"f(\d+)",pg).group(1)); S.append(s)
                    cur=[]
                else:
                    if not cur: st=j
                    cur.append(w)
        if sum(len(s.w) for s in S)>=minpage: out+=S
    return out
def simmat(words):
    V=sorted(set(words)); ix={w:i for i,w in enumerate(V)}; M=np.zeros((len(V),len(V)),np.float32)
    for i,a in enumerate(V):
        for j in range(i+1): M[i,j]=M[j,i]=like(a,V[j])
    return V,ix,M
def linegap(S,gaps=(1,2,3,4,5,6),f=like):
    """per stretch: (page, for each gap: sum(like - line mean), number)"""
    pages={}; 
    for s in S:
        n=len(s.w); K=[[f(a,b) for b in s.w] for a in s.w]; m=sum(K[i][j] for i in range(n) for j in range(i))/(n*(n-1)/2)
        v=pages.setdefault(s.page,np.zeros((len(gaps),2)))
        for gi,g in enumerate(gaps):
            if n>g: v[gi]+= (sum(K[i][i+g]-m for i in range(n-g)),n-g)
    return pages
def bootpages(P,reps=4000,seed=0):
    A=np.array(list(P.values())); r=np.random.default_rng(seed); o=100*A[...,0].sum(0)/A[...,1].sum(0)
    W=r.multinomial(len(A),[1/len(A)]*len(A),size=reps); B=100*np.tensordot(W,A[...,0],1)/np.tensordot(W,A[...,1],1)
    return o,B
def fmt(o,B): return f"{o:+.2f} [{np.quantile(B,.025):+.2f},{np.quantile(B,.975):+.2f}]"
