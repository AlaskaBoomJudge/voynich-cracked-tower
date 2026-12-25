from common import *
def carry(T,kind,k=30,boot=0,same_end=True):
    """as=match of company between two uses of the SAME common word on one page, ad=on other pages of the section, bs,bd=the same for a different word (with the same joining sign).
    company=next word start+rest: whole next word (among 60 commonest) for next/prev; line place for place. returns own=as-bs, away=ad-bd, share kept=away/own"""
    tot=Counter(w for _,L in T for l in L for w in l[0]); W=[w for w,_ in tot.most_common(k)]; S={w:i for i,(w,_) in enumerate(tot.most_common(60))}; R=[]; nl=0
    G={}; 
    for p,(nm,L) in enumerate(T):
        m=meta.get(nm,{}); g=G.setdefault(m.get("H","?")+m.get("L","?")+m.get("I","?"),len(G))
        for q,*_ in L:
            nl+=1
            for i,w in enumerate(q):
                if kind=="next" and i<len(q)-1: R.append((w,w[-1],S.get(q[i+1],-1),nl,p,g))
                elif kind=="prev" and i: R.append((w,w[0],S.get(q[i-1],-1),nl,p,g))
                elif kind=="place" and len(q)>=5: R.append((w,"",0 if i==0 else 1 if i==1 else 4 if i==len(q)-1 else 3 if i==len(q)-2 else 2,nl,p,g))
    w=np.array([r[0] for r in R]); e=np.array([r[1] for r in R]); c=np.array([r[2] for r in R]); lv=[np.array([r[i] for r in R]) for i in(3,4,5)]
    K=61; res=[]
    # per page contributions so pages can be redrawn
    for x in W:
        a=w==x
        if a.sum()<30: continue
        end=x[-1] if kind=="next" else x[0] if kind=="prev" else ""
        o=(w!=x)&(e==end) if same_end else w!=x
        def M(m,l,n): Z=np.zeros((n,K)); np.add.at(Z,(l[m],c[m]),1.); return Z   # c=-1 -> last column
        n=[v.max()+1 for v in lv]; A=[M(a,lv[i],n[i]) for i in range(3)]; O=[M(o,lv[i],n[i]) for i in range(3)]
        f=lambda U,V:((U[:,:-1]*V[:,:-1]).sum(),(U.sum(1)*V.sum(1)).sum())  # rare words never count as a match
        q=lambda U,V,hi,lo:np.subtract(f(U[hi],V[hi]),f(U[lo],V[lo]))
        r=[q(A,A,1,0),q(O,A,1,0),q(A,A,2,1),q(O,A,2,1)]
        if min(z[1] for z in r)<=0: continue
        res.append([z[0]/z[1] for z in r]+[r[0][1]])
    r=np.array(res); u=r[:,4]
    def g(ix): v=(r[ix,:4]*u[ix,None]).sum(0)/u[ix].sum(); return np.array([v[0]-v[1],v[2]-v[3]])
    return g(np.arange(len(r)))
def ctext(T,n=1):
    s=""
    for kind in("next","prev","place"):
        a,b=1000*carry(T,kind); s+=f" {kind}: own page {a:5.1f} other pages {b:5.1f};"
    return s
def shuf(T):
    """whole lines swapped between pages of a section, so no page has anything of its own"""
    G={}; o=[(n,list(L)) for n,L in T]
    for p,(nm,L) in enumerate(T): m=meta.get(nm,{}); G.setdefault(m.get("H","?")+m.get("L","?")+m.get("I","?"),[]).extend((p,i) for i in range(len(L)))
    for v in G.values():
        for (p,i),j in zip(v,R0.permutation(len(v))): a,b=v[j]; o[p][1][i]=(T[a][1][b][0],)+T[p][1][i][1:]
    return o
def mean(Ts):
    s=""
    for kind in("next","prev","place"): x=1000*np.array([carry(T,kind) for T in Ts]); s+=f" {kind} {x[:,0].mean():5.1f}/{x[:,1].mean():5.1f}"
    return s
def show(n,Ts): row(n,Ts,False); print("      company of common words, own page / other pages (x1000):"+mean(Ts),flush=True)
