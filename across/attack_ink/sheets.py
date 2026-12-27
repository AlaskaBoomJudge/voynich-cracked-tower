"""Sheet as the unit: directed joins, the 24 page orders, the 720 sheet orders. Columns front top, front foot, back top, back foot."""
import itertools,numpy as np; from stars import H,O,F,AS,table,ends
P4="ar av br bv".split(); PE=list(itertools.permutations(range(4))); nm=lambda q:" ".join(P4[i] for i in q)
def vals(D,m="dark",cut=.25):
    """T[s,k], B[s,k]: top and foot of page k of sheet s, each centered and scaled over all pages of the same side (nan = f116v)"""
    T=np.full((6,4),np.nan); B=T.copy()
    for s,(a,b) in enumerate(AS):
        for k,p in enumerate((f"f{a}r",f"f{a}v",f"f{b}r",f"f{b}v")):
            if p=="f116v": continue
            t,f=ends(D[p],cut); v=np.array([r[m] for r in D[p]]); T[s,k],B[s,k]=np.median(v[t]),np.median(v[f])
    raw=T.copy(),B.copy()
    for X in(T,B):
        for c in((0,2),(1,3)): X[:,c]=(X[:,c]-np.nanmean(X[:,c]))/np.nanstd(X[:,c])
    return T,B,raw
def join(T,B,i,j,rows,f):
    """foot of page i with top of page j in the same sheet, exact shuffle of sheets"""
    r=[s for s in rows if np.isfinite(B[s,i]) and np.isfinite(T[s,j])]; b,t=B[r,i],T[r,j]; g=(lambda q:np.mean(b*t[q])) if f=="link" else (lambda q:-np.mean(abs(b-t[q]))); v=[g(list(q)) for q in itertools.permutations(range(len(r)))]; return v[0],np.mean(np.array(v)>=v[0]-1e-9),len(r)
if __name__=="__main__":
    rng=np.random.default_rng(1); n=0
    for tag,D in(("own 2014",H),("own 2004",O),("starink",F)):
        T,B,raw=vals(D); print("\n=====",tag)
        for rt,rows in(("all sheets",range(6)),("without 104/115",[0,2,3,4,5])):
            rows=list(rows); print("--",rt,"| directed joins inside a sheet: mean product of z values, exact p over sheet shuffles; centered r in brackets")
            for i in range(4):
                o=[]
                for j in range(4):
                    if i==j: continue
                    v,p,k=join(T,B,i,j,rows,"link"); n+=1; r=[s for s in rows if np.isfinite(B[s,i]+T[s,j])]; o.append(f"{P4[i]} foot > {P4[j]} top {v:+.2f} p {p:.3f} ({np.corrcoef(B[r,i],T[r,j])[0,1]:+.2f})")
                print("   "+" | ".join(o))
            R=[s for s in rows if s!=5]
            for f in("link","gap"):
                J=np.zeros((len(R),4,4)); 
                for a,s in enumerate(R):
                    for i in range(4):
                        for j in range(4): J[a,i,j]=B[s,i]*T[s,j] if f=="link" else -abs(B[s,i]-T[s,j])
                sc=np.array([[J[a][list(q[:-1]),list(q[1:])].mean() for q in PE] for a in range(len(R))]); m=sc.mean(0); o=np.argsort(-m); rk=int((m>m[0]+1e-9).sum()+1); sh=np.array([sc[np.arange(len(R)),rng.integers(0,24,len(R))].mean() for _ in range(20000)]); n+=1
                named={"front back front back":(0,1,2,3),"back leaf first":(2,3,0,1),"outside first bv ar av br":(3,0,1,2),"flat faces ar-bv":(3,0,1,2)}
                bl=PE.index((2,3,0,1)); per=lambda q:sc[:,PE.index(q)]
                print(f"   24 orders, {f}, {len(R)} sheets: folded order rank {rk}, score {m[0]:+.2f}, beats a random order p {np.mean(sh>=m[0]-1e-9):.3f}; back leaf first rank {int((m>m[bl]+1e-9).sum()+1)}; best three:",", ".join(f"{nm(PE[k])} {m[k]:+.2f}" for k in o[:3]),"| sheets where folded ranks:",[int((sc[a]>sc[a,0]+1e-9).sum()+1) for a in range(len(R))])
        # (f) sheet orders: last page foot to the next sheet's first page top
        for lab,last,first in(("folded, a first",3,0),("folded, b first",1,2)):
            for f in("link","gap"):
                L=[B[s,3] if np.isfinite(B[s,3]) else B[s,2] for s in range(6)] if last==3 else B[:,1]; X=np.array([[L[i]*T[j,first] if f=="link" else -abs(L[i]-T[j,first]) for j in range(6)] for i in range(6)]); Q=list(itertools.permutations(range(6))); v=np.array([X[list(q[:-1]),list(q[1:])].mean() for q in Q]); a,b=v[0],v[Q.index((5,4,3,2,1,0))]; n+=2; w=Q[int(np.argmax(v))]
                fw=X[range(5),range(1,6)]; bw=X[range(1,6),range(5)]; d=fw-bw; fl=np.mean([abs(np.dot(s,d))>=abs(d.sum())-1e-9 for s in itertools.product((1,-1),repeat=5)])
                print(f"   sheet order, {lab}, {f}: 105 first {a:+.2f} rank {int((v>a+1e-9).sum()+1)}/720 | 103 first {b:+.2f} rank {int((v>b+1e-9).sum()+1)}/720 | first against last p {fl:.2f} | best {[AS[i][0] for i in w]} {v.max():+.2f}")
    print("\njoins and scores looked at",n)
    print("\nraw ink, own 2014: sheet | tops ar av br bv | feet"); T,B,raw=vals(H); [print(AS[s],raw[0][s].round(2),raw[1][s].round(2)) for s in range(6)]
