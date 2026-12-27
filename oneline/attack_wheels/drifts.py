"""Attack on the drift report: (1) can the 'ends do not meet' score see a ring at all? (2) waves of 19-24 sheets on both halves and IT2a; (3) end-to-start link and 'lean' replicated; (4) power when halves have their own noise; (5) IT ring score"""
from wbase import *; import math
g=np.random.default_rng(6); pr=lambda *a:print(*a,flush=True); T={s:text(s) for s in ("ZL","IT")}; H={}
V=prof(pairs(T["ZL"],(0,1)))[1]
for s in T: H[s]=[prof(pairs(T[s],(h,)),V)[0] for h in (0,1)]
# cross-half distances: noise of one half does not add
def D2(X,Y,I,J): return ((X[I].mean(0)-X[J].mean(0))@(Y[I].mean(0)-Y[J].mean(0)))
def score(X,Y,I,J,M): d=lambda a,b:math.sqrt(max(D2(X,Y,a,b),0)); return d(I,J)/(d(I,M)+d(M,J))
MID=np.setdiff1d(np.arange(N),np.r_[IA,IB])
pr("== 1. ends score (1 straight, 0 closed), own version, halves crossed:",{s:round(score(*H[s],IA,IB,MID),3) for s in H})
ks=["A-plants","A-jars","B-plants","B-stars","B-bathing"]
for s in H: pr(s,"distances",[[round(math.sqrt(max(D2(*H[s],np.where(nm==a)[0],np.where(nm==b)[0]),0)),2) if a!=b else 0 for b in ks] for a in ks])
pr("distances from A plants by single B or jar kind: is bathing the farthest because it was picked as the farthest? next largest:",{s:sorted([(round(math.sqrt(max(D2(*H[s],np.where(nm==a)[0],np.where(nm==b)[0]),0)),2),a,b) for i,a in enumerate(ks) for b in ks[i+1:]])[-3:] for s in H})
# planted full ring: sheets sit evenly on a CLOSED circle; then do what the project did: main direction, call the two far ends A and B, score
R=(H["ZL"][0]+H["ZL"][1])/2; mu=R.mean(0); U=np.linalg.svd(R-mu,full_matrices=False)[2][:2]; noise=(H["ZL"][0]-H["ZL"][1])/np.sqrt(2)   # noise of one half
def world(deg,rand=True,sheet=.0):
    a=np.radians(deg)*(g.random(N) if rand else np.arange(N)/N); r=np.sqrt(((R-mu)@U[0]).var()*2); c=mu+r*np.c_[np.cos(a),np.sin(a)]@U; f=lambda:c+noise[g.integers(0,N,N)]*g.choice([-1,1],N)[:,None]; return a,f(),f()
def far(X,Y,n1=23,n2=5):
    m=(X+Y)/2; m=m-m.mean(0); q=np.argsort(np.linalg.svd(m,full_matrices=False)[2][0]@m.T); return q[:n1],q[-n2:],q[n1:-n2]
def gap(X,Y):
    """largest empty stretch around the circle, seen from the middle of the 2 main directions (points placed with both halves)"""
    m=(X+Y)/2; m=m-m.mean(0); q=m@np.linalg.svd(m,full_matrices=False)[2][:2].T; A=np.c_[2*q,np.ones(len(q))]; s=np.linalg.lstsq(A,(q**2).sum(1),rcond=None)[0]; c=s[:2]; r=math.sqrt(s[2]+c@c); e=np.sort(np.degrees(np.arctan2(*(q-c).T))); d=np.hypot(*(q-c).T); return max(np.diff(np.r_[e,e[0]+360])),d.std()/d.mean()
pr("real book put through the same steps (ends picked by the main direction, 23 and 5 sheets):",round(score(*H["ZL"],*far(*H["ZL"])),2),"| largest empty stretch (degrees), uneven radius:",{s:tuple(np.round(gap(*H[s]),2)) for s in H})
for d in (180,240,300,360):
    z=[];w=[]
    for _ in range(400): a,X,Y=world(d); z.append(score(X,Y,*far(X,Y))); w.append(gap(X,Y))
    w=np.array(w); pr(f"  sheets evenly on an arc of {d} deg, ends picked by the main direction: ends score middle {np.nanmedian(z):.2f}, 5-95% {np.round(np.nanquantile(z,[.05,.95]),2)}; share at or above the real .87: {np.mean(np.array(z)>=.87):.2f}; largest empty stretch middle {np.median(w[:,0]):.0f}, 5-95% {np.quantile(w[:,0],[.05,.95]).round()}; radius unevenness {np.median(w[:,1]):.2f}")
# 2. waves
SG=list("oeyadiClkrnqtSspmTK")
def shares(t,h):
    C=np.zeros((N,len(SG)+1)); I={c:i for i,c in enumerate(SG)}
    for i,j,k,q,n,w in t:
        if k%2==h:
            for c in w: C[i,I.get(c,-1)]+=1
    return np.sqrt(C/C.sum(1,keepdims=True))[:,:-1]
P=1/np.arange(1/24,1/3,1/188); x=np.arange(N)+.5; Cb=np.linalg.qr(np.vander(x/23.5-1,4))[0]; Q=[]
for p in P: B=np.c_[np.cos(2*np.pi*x/p),np.sin(2*np.pi*x/p)]; B-=Cb@(Cb.T@B); Q.append(np.linalg.qr(B)[0].T)
Q=np.array(Q); res=lambda Y:Y-Cb@(Cb.T@Y)
def wav(Y): Y=res(Y); E=((Q@Y)**2).sum(1)/(Y*Y).sum(0); return E
def show(Y,o,lab):
    Y=Y[o]; E=wav(Y); b=(E.max(),E.mean(1).max()); r0=res(Y); G=grp[o]; F=Y-r0; Z={"free":[], "inside groups":[]}
    for _ in range(3000):
        for k in Z:
            p=g.permutation(N) if k=="free" else np.arange(N)
            if k!="free":
                for a in set(G): i=np.where(G==a)[0]; p[i]=g.permutation(i)
            e=wav(F+r0[p]); Z[k].append((e.max(),e.mean(1).max()))
    i,j=np.unravel_index(E.argmax(),E.shape); pr(f"  {lab}: single {SG[j]} {P[i]:.1f} sheets, all signs {P[E.mean(1).argmax()]:.1f} sheets; p single, all: "+"; ".join(f"leftovers shuffled {k} {np.mean(np.array(z)>=np.array(b)-1e-12,0).round(3)}" for k,z in Z.items()))
pr("== 2. waves 3-24 sheets after a cube, own nulls")
for s in T:
    for h in (0,1): show(shares(T[s],1-h),np.argsort(place(H[s][h])),f"{s} line from half {h+1}")
# 3. drifts
QS=[np.where(grp==k)[0] for k in sorted(set(grp)) if (grp==k).sum()>2]; AL=np.concatenate(QS)
def inn(y): z=np.zeros(N); 
def inn(y):
    z=np.zeros(N)
    for i in QS: z[i]=y[i]-y[i].mean()
    return z
def mi(a,b): c=Counter(zip(a,b)); u,v=Counter(a),Counter(b); n=len(a); return sum(m/n*math.log(m*n/(u[i]*v[j])) for (i,j),m in c.items())
def link(t,h):
    o=[]
    for i in range(N):
        A=[];B=[]; last=None
        for x in t:
            if x[0]==i and x[2]%2==h:
                if last and last[:3]==x[:3]: A.append(last[5][-1]); B.append(x[5][0])
                last=x
        B=np.array(B); o.append(mi(A,B)-np.mean([mi(A,g.permutation(B)) for _ in range(100)]))
    return np.array(o)
def variety(t,h):
    o=[]
    for i in range(N): w=np.array([x[5] for x in t if x[0]==i and x[2]%2==h]); o.append(np.mean([len(set(g.choice(w,60,replace=False))) for _ in range(100)]))
    return np.array(o)
pr("== 3. inside-group drift, r and p (one measure, not corrected)")
for nme,f in (("end-to-start link",link),("word variety per 60",variety)):
    for s in T:
        r=[]
        for h in (0,1):
            a,b=inn(place(H[s][h])),inn(f(T[s],1-h)); c=lambda u,v:u@v/math.sqrt((u@u)*(v@v)); v=c(a,b); z=[]
            for _ in range(5000):
                e=np.arange(N)
                for i in QS: e[i]=g.permutation(i)
                z.append(c(a[e],b))
            r.append(f"{v:+.2f} p {np.mean(np.abs(z)>=abs(v)):.3f}")
        pr(f"  {nme:22s}{s}: line from odd, test even {r[0]} | swapped {r[1]}")
a,b=(inn(place(H["ZL"][h]))[AL] for h in (0,1)); rel=np.corrcoef(a,b)[0,1]; pr("place inside groups, half against half: r %.2f"%rel)
# 4. power with own noise per half; bar as in 19 measures (about p .0034 two-sided, 42 sheets less 5 groups less 1)
from scipy.stats import t as Td
df=len(AL)-len(QS)-1; q=Td.ppf(1-.0027/2,df); bar=q/math.sqrt(df+q*q); xx=(a+b)/(a+b).std()
for r in (.3,.5,.7,.8):
    w=[]
    for share in (1,.5,0):   # share of the leftover spread that both halves have in common
        n=0
        for _ in range(3000): c=g.standard_normal(len(AL)); e=[math.sqrt(share)*c+math.sqrt(1-share)*g.standard_normal(len(AL)) for _ in (0,1)]; n+=all(abs(np.corrcoef(r*xx+math.sqrt(1-r*r)*u,p)[0,1])>=bar for u,p in zip(e,(a,b)))
        w.append(round(n/3000,2))
    pr(f"  drift r {r}: found in both halves if leftovers are shared fully {w[0]}, half {w[1]}, not at all {w[2]}")
