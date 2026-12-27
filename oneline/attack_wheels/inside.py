"""After seeing the first W result (slow waves inside pages, periods longer than a page). Is that a change down the page? Each page's own straight or bent slope taken out (from the lines), periods 50-400 words only, lines shuffled inside pages after that. Then planted wheels for the same test."""
from wheels import *
LIM=[(50,400),(5.8,47)]
def slope(t,Z,deg):
    Z=Z.copy()
    for p in np.unique(t.lp):
        i=np.where(t.lp==p)[0]; d=min(deg,max(len(i)-3,0)); w=np.sqrt(t.len[i])[:,None]; V=np.vander(np.linspace(-1,1,len(i)) if len(i)>1 else np.zeros(1),d+1); Z[i]-=t.len[i][:,None]*(V@np.linalg.lstsq(V*w,Z[i]/t.len[i][:,None]*w,rcond=None)[0])
    return Z
def fr(t,c): f=freq(t,c); return f[(1/f>=LIM[c][0])&(1/f<=LIM[c][1])]
def null(a): src,c,deg,seed,n=a; t=Txt(src); Z=slope(t,t.lines(t.Y,"page")[0],deg); f=fr(t,c); g=np.random.default_rng([13,c,seed]); return np.array([Wpow(t,Z,c,f,shuf(t,g)) for _ in range(n)],np.float32)
def pj(a):
    c,P,q,kd,seed,m,d,mk=a; t=Txt("ZL"); f=fr(t,c); g=np.random.default_rng([14,c,P,int(q*100),len(kd),seed]); k=SMP[seed%5]; Y=t.Y.copy(); Y[:,k]=plant(t,c,P,q,k,g.permutation(N),g,kd); z=(Wpow(t,slope(t,t.lines(Y,"page")[0],2),c,f)-m)/d; b=best(z,f); return a[:4],b[0]>=mk and b[2]==k,b[0]>=mk and b[2]==k and min(abs(np.log(b[1]*h/P)) for h in (1,2,3,4))<np.log(1.15)
if __name__=="__main__":
    M={}
    with ProcessPoolExecutor(6) as ex:
        for s in ("ZL","IT"):
            for c in (0,1):
                for deg in (0,1,2):
                    t=Txt(s); f=fr(t,c); S=Wpow(t,slope(t,t.lines(t.Y,"page")[0],deg),c,f); z=np.concatenate(list(ex.map(null,[(s,c,deg,i,50) for i in range(6)]))); m,d=z.mean(0),z.std(0); q=(S-m)/d; mx=((z-m)/d).reshape(len(z),-1).max(1); b=best(q,f); M[s,c,deg]=(m,d,np.quantile(mx,.95))
                    print(f"{s} {['words','lines'][c]} slope degree {deg}: best z {b[0]:.1f} at {b[1]:.1f} {SER[b[2]]} p {(1+(mx>=b[0]).sum())/(len(mx)+1):.3f} (5% mark {np.quantile(mx,.95):.1f}); by series {[(SER[k],round(float(q[:,k].max()),1),round(float(1/f[q[:,k].argmax()]),1)) for k in np.argsort(-q.max(0))[:4]]}",flush=True)
        D=defaultdict(list)
        for a,*r in ex.map(pj,[(c,P,q,kd,i,*M["ZL",c,2]) for c,Ps in ((0,(100,200,350)),(1,(12,24,40))) for P in Ps for kd in ("smooth","jumbled") for q in (.1,.25,.5) for i in range(40)],chunksize=5): D[a].append(r)
        for a,r in D.items(): print("planted, slope degree 2:",["words","lines"][a[0]],a[1],f"{a[2]:.0%}",a[3],"found, found with right period (or 1/2, 1/3, 1/4 of it)",np.mean(r,0).round(2),flush=True)
