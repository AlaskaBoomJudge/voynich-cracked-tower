"""Practice only. Real broken lines are used for their layout (positions, counts), never their darkness links."""
from ink import *
import sys
def corr(x):
    x=np.array([q for q in x if None not in q],float)
    return (np.corrcoef(x.T)[0,1] if len(x)>9 else np.nan),len(x)
def score(U):
    """U = list of (left i, right i, left i+1, right i+1), each a list of darkness values"""
    g=[(a[-1],b[0]) for a,b,c,d in U]; f=[(b[-1],c[0]) for a,b,c,d in U]
    l=[(a[-1],c[0]) for a,b,c,d in U if len(a)>1 and len(c)>1]; r=[(b[-1],d[0]) for a,b,c,d in U if len(b)>1 and len(d)>1]
    v=[corr(x)[0] for x in (g,f,l,r)]
    return np.array([(v[0]+v[1]-v[2]-v[3])/2]+v)
def unbroken(P,hands,least=2):
    """paragraph stretches of unbroken rows with 4+ words: list of (page, [z rows])"""
    out=[]
    for p,v in P.items():
        if v['hand'] not in hands: continue
        cur=[];last=None
        for r in v['rows']+[dict(text=False)]:
            ok=r['text'] and r['n']==0 and len(r['w'])>=4
            if cur and (not ok or r['par']!=last):
                if len(cur)>=least: out.append((p,cur))
                cur=[]
            if ok: cur.append(r['z']); last=r['par']
    return out
def layout(P,sec='H'):
    """real broken layouts: per page, list of (row pair) with word index ranges and positions"""
    out=[]
    for p,v in P.items():
        if sec and v['sec'] not in sec: continue
        Q=broken({p:v}); V=pairs(Q)
        if V: out.append((p,v['hand'],V))
    return out
if __name__=='__main__':
    P=clean(load('IT')); LY=layout(P); rng=np.random.default_rng(5)
    from collections import Counter
    n=Counter()
    for p,h,V in LY: n['1' if h=='1' else '23']+=len(V)
    print('row pairs on plant pages (scribe 5 pooled with 23 for size)',n,'pages',len(LY))
    N=int(sys.argv[1]) if len(sys.argv)>1 else 300
    # 1 and 2: real unbroken lines
    def cutdraw(kind,only=None,drop=1):
        U=[]
        for h,m in n.items():
            if only and h!=only: continue
            S=pool[h]; got=0
            while got<m:
                p,z=S[rng.integers(len(S))]
                if kind=='across':
                    f=rng.uniform(.3,.6)
                    c=[]
                    for r in z:
                        i=min(max(int(round(f*len(r))),1),len(r)-1-drop) ; c.append((r[:i],r[i+drop:]))
                else:
                    k=len(z)//2
                    if k<2: continue
                    c=[(z[i],z[k+i]) for i in range(k)]
                    if rng.random()<.5: c=[(a[:max(2,len(a)//2)] if 0 else a,b) for a,b in c]
                for (a,b),(e,d) in zip(c,c[1:]):
                    if got<m: U.append((a,b,e,d)); got+=1
        return U
    pool={h:unbroken(P,h) for h in ('1','23')}
    print('unbroken stretches',{h:len(x) for h,x in pool.items()})
    def show(t,X):
        X=np.array(X); print(f'{t:44s} S {np.nanmean(X[:,0]):+.3f} (5-95% {np.nanquantile(X[:,0],.05):+.3f} {np.nanquantile(X[:,0],.95):+.3f}) above 0: {np.mean(X[:,0]>0):.2f} | gap {np.nanmean(X[:,1]):+.2f} turn {np.nanmean(X[:,2]):+.2f} left {np.nanmean(X[:,3]):+.2f} right {np.nanmean(X[:,4]):+.2f}',flush=True); return X[:,0]
    for only in (None,'1','23'):
        show(f'1 real lines cut, scribes {only or "all"}',[score(cutdraw('across',only)) for _ in range(N)])
        show(f'2 real paragraphs as blocks, {only or "all"}',[score(cutdraw('blocks',only)) for _ in range(N)])
    # likeness of words not written in turn, by distance on the page (unbroken lines, one to four rows apart)
    def spatial(hands):
        B={}
        for p,v in P.items():
            if v['hand'] not in hands: continue
            R=[(k,r) for k,r in enumerate(v['rows']) if r['text'] and r['n']==0]
            for k,r in R:
                for k2,q in R:
                    if not 1<=k2-k<=6: continue
                    for w,z in list(zip(r['w'],r['z']))[1:-1]:
                        for x,y in list(zip(q['w'],q['z']))[1:-1]:
                            if z is None or y is None: continue
                            d=np.hypot((w[0]+w[1]-x[0]-x[1])/2,w[2]-x[2])
                            if d<360: B.setdefault(int(d//40)*40+20,[]).append((z,y))
        return {d:(round(corr(b)[0],3),len(b)) for d,b in sorted(B.items())}
    sp={h:spatial(h) for h in ('1','23')}; print('likeness by distance',sp)
    # 3: pour real sequences into real broken layouts
    from scipy.linalg import cholesky
    def fit(h):
        d=np.array(list(sp[h]));r=np.array([x[0] for x in sp[h].values()])
        best=min(((np.sum((A*np.exp(-d/L)+0-r)**2),A,L) for A in np.arange(0,.5,.02) for L in (40,60,90,130,200)),key=lambda t:t[0]); return best[1:]
    fld={h:fit(h) for h in ('1','23')}; print('light field strength and reach',fld)
    seqs={h:[[x for r in z for x in r] for p,z in unbroken(P,h,1)] for h in ('1','23')}
    def fake(order,only=None,extra=0.):
        U=[]
        for p,h0,V in LY:
            h='1' if h0=='1' else '23'
            if only and h!=only: continue
            # chain row pairs into stacks
            st=[];
            for a,b in V:
                if st and st[-1][-1] is a: st[-1].append(b)
                else: st.append([a,b])
            for s in st:
                cells=[(i,sd,j,w) for i,q in enumerate(s) for sd in (0,1) for j,w in enumerate(q['AB'[sd]])]
                o=sorted(range(len(cells)),key=lambda c:(cells[c][0],cells[c][1],cells[c][2]) if order=='across' else (cells[c][1],cells[c][0],cells[c][2]))
                need=len(cells); q=[]
                while len(q)<need: q+=seqs[h][rng.integers(len(seqs[h]))]
                k0=rng.integers(len(q)-need+1); q=q[k0:k0+need]
                xy=np.array([[(w[0]+w[1])/2,w[2] or c['yl']] if w else [0,0] for (i,sd,j,w) in cells for c in [s[i]]],float)
                xy=np.nan_to_num(xy.astype(float)); A,L=fld[h]; A=A+extra
                D2=np.hypot(*(xy[:,None]-xy[None]).transpose(2,0,1)); K=np.exp(-D2/L)+1e-6*np.eye(need)
                F=np.linalg.cholesky(K)@rng.standard_normal(need)
                z=[None]*need
                for c,x in zip(o,q): z[c]=None if x is None else np.sqrt(1-A)*x+np.sqrt(A)*F[c]
                g=[([],[]) for _ in s]
                for (i,sd,j,w),x in zip(cells,z): g[i][sd].append(x)
                U+=[(*g[i],*g[i+1]) for i in range(len(s)-1)]
        return U
    for only in (None,'1','23'):
        for extra in (0,.15):
            a=show(f'3 poured across, {only or "all"}, extra light {extra}',[score(fake('across',only,extra)) for _ in range(N)])
            b=show(f'3 poured as blocks, {only or "all"}, extra {extra}',[score(fake('blocks',only,extra)) for _ in range(N)])
            t=(a.mean()+b.mean())/2; print('   midpoint',round(t,3),'right',round((np.mean(a>t)+np.mean(b<=t))/2,3))
