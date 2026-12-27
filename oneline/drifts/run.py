"""Tests 1, 2, 4 of oneline/WHEEL_PROTOCOL.md. Place on the line from one half of the lines, all tests on the other half, then swapped."""
import sys; from lib import *; from concurrent.futures import ProcessPoolExecutor
from scipy.sparse import csr_matrix
SH=json.load(open("oneline/sheets.json")); F=json.load(open("human/attack_pen_ruler/main.json")); K=json.load(open("human/attack_sheet_causes/feats.json"))
N=len(SH); nm=np.array([s["g"] for s in SH]); grp=np.array([s["H"]+s["g"] for s in SH]); iA=np.where(nm=="A-plants")[0]; iB=np.where(nm=="B-bathing")[0]
LN=[(i,j,k,l,b) for i,s in enumerate(SH) for j,p in enumerate(s["pages"]) for k,(l,b,_) in enumerate(PG[p])]   # sheet,page,line no,words,paragraph start
ty=sorted({w for x in LN for w in x[3]}); TI={w:i for i,w in enumerate(ty)}
T=np.array([(i,j,k%2,TI[w],0<q<len(l)-1) for i,j,k,l,b in LN for q,w in enumerate(l)]); tS,tP,tH,tW,tI=T.T
CC=lambda f:Counter(x for w in (ty[a] for a in tW) for x in f(w))
c2=CC(lambda w:[w[i:i+2] for i in range(len(w)-1)]); c1=CC(lambda w:w); V2=sorted(x for x in c2); SG=sorted((x for x in c1 if c1[x]>=500 and x!="?"),key=lambda x:-c1[x])
def tm(V,f): I={x:i for i,x in enumerate(V)}; r=[(a,I[x]) for a,w in enumerate(ty) for x in f(w) if x in I]; return csr_matrix((np.ones(len(r)),np.array(r).T),(len(ty),len(V)))
M2=tm(V2,lambda w:[w[i:i+2] for i in range(len(w)-1)]); M1=tm(SG,lambda w:w); Mall=np.array([len(w) for w in ty],float); n2=len(V2)
def Z(W):
    """two halves: square roots of pair shares (inner words) next to square roots of sign shares (all words)"""
    o=[]
    for h in (0,1):
        a=(tH==h)&(tI==1); A=csr_matrix((np.ones(a.sum()),(tS[a],W[a])),(N,len(ty)))@M2; a=tH==h; B=csr_matrix((np.ones(a.sum()),(tS[a],W[a])),(N,len(ty)))
        A=A.toarray(); L=B@Mall; o.append(np.hstack([np.sqrt(A/A.sum(1,keepdims=True)),np.sqrt((B@M1).toarray()/L[:,None])]))
    return o
nh=np.array([[np.sum((tS==i)&(tH==h)) for i in range(N)] for h in (0,1)],float)
def place(X):
    X=X[:,:n2]; a=X[iA].sum(0); b=X[iB].sum(0); A=np.tile(a/len(iA),(N,1)); B=np.tile(b/len(iB),(N,1)); A[iA]=(a-X[iA])/(len(iA)-1); B[iB]=(b-X[iB])/(len(iB)-1); d=B-A
    return ((X-A)*d).sum(1)/(d*d).sum(1)
FQ=np.arange(1/24,1/3+1e-9,1/(4*N)); PER=1/FQ
def basis(t):
    u=2*(t-t.min())/(t.max()-t.min())-1; C=np.linalg.qr(np.vander(u,4))[0]; o=[]
    for f in FQ: B=np.c_[np.cos(2*np.pi*f*t),np.sin(2*np.pi*f*t)]; B-=C@(C.T@B); o.append(np.linalg.qr(B)[0].T)
    return C,np.array(o)
BS=basis(np.arange(N)+.5)
def waves(Y,b=BS):
    """share of what is left after the cubic bend that one wave explains: periods x signs"""
    C,Q=b; Y=Y-C@(C.T@Y); return ((Q@Y)**2).sum(1)/(Y*Y).sum(0)
def top(R): m=R.mean(1); i=np.unravel_index(R.argmax(),R.shape); return R.max(),m.max(),i[1],PER[i[0]],PER[m.argmax()]
class Book:
    """made-up books: drift of the asked shape along the real line + sheet noise and counting noise of the real size"""
    def __init__(s,Za,Zb,shape="smooth"):
        m=(Za+Zb)/2; s.p=place(m); D=(Za-Zb)/np.sqrt(2); s.md=D.mean(0); s.D=(D-s.md)*np.sqrt(nh.sum(0)/2)[:,None]
        C=np.vander(s.p,4); fit=lambda y:C@np.linalg.lstsq(C,y,rcond=None)[0]; s.c=fit(m); Ra,Rb=Za-fit(Za),Zb-fit(Zb); 
        S=(Ra@Rb.T+Rb@Ra.T)/2; U=np.linalg.qr(np.vstack([Ra,Rb]).T)[0]; q=(U.T@Ra.T)@(Rb@U)/(N-4); q=(q+q.T)/2; w,v=np.linalg.eigh(q); tr=max(w.sum(),1e-9); w=np.maximum(w,0); s.L=(U@v)*np.sqrt(w*tr/w.sum()); s.L=s.L[:,w>0]
        if shape=="line": C=np.vander(s.p,2); s.c=C@np.linalg.lstsq(C,m,rcond=None)[0]
        if shape=="mix": e=lambda I:(m[I]**2).mean(0); x=np.clip(s.p,0,1)[:,None]; s.c=np.sqrt((1-x)*e(iA)+x*e(iB))
        if shape=="groups": 
            r=m-s.c
            for k in set(grp):
                i=np.where(grp==k)[0]
                if len(i)>2: s.c[i]+=r[i].mean(0)
    def draw(s,g):
        x=s.c+g.standard_normal((N,s.L.shape[1]))@s.L.T; f=lambda h:x+s.D[g.integers(0,N,N)]*g.choice([-1,1],N)[:,None]/np.sqrt(nh[h])[:,None]; return f(0),f(1)
def null2(Za,Zb,h,n,g,shape="smooth"):
    B=Book(Za,Zb,shape); o=[]
    for _ in range(n): z=B.draw(g); o.append(top(waves(z[1-h][np.argsort(place(z[h])),n2:]))[:2])
    return np.array(o)
pv=lambda z,x:(1+np.sum(z>=x-1e-12))/(1+len(z))
def verdict2(Za,Zb,n,g,shape="smooth"):
    r=[]
    for h in (0,1):
        t=top(waves((Za,Zb)[1-h][np.argsort(place((Za,Zb)[h])),n2:])); z=null2(Za,Zb,h,n,g,shape); r.append((t,pv(z[:,0],t[0]),pv(z[:,1],t[1])))
    a,b=r; cl=lambda x,y:abs(np.log(x/y))<=np.log(1.1)
    p1=a[1]<=.05 and b[1]<=.05; p2=a[2]<=.05 and b[2]<=.05; return p1,p1 and a[0][2]==b[0][2] and cl(a[0][3],b[0][3]),p2,p2 and cl(a[0][4],b[0][4]),a[1]<=.05,a[2]<=.05
# ---- planted wheel: 8 settings; a caused word is drawn from the group's own words that fit the setting
SW=list("qkCtSlrn"); GP={k:tW[np.isin(tS,np.where(grp==k)[0])] for k in set(grp)}
def plant(share,per,unit,kind,wrong,g):
    o=np.argsort(place(REAL[0]+REAL[1]));
    if wrong:
        i=0
        while i<N-1:
            if g.random()<.5: o[[i,i+1]]=o[[i+1,i]]; i+=2
            else: i+=1
    W=tW.copy(); st=g.permutation(8); th=g.integers(0,8,len(ty)); has=np.array([[c in w for c in SW] for w in ty]); c=0; ph=g.random()
    for r,s in enumerate(o):
        i=np.where(tS==s)[0]; n=len(i); t=(c+np.arange(n))/per if unit=="words" else (r+np.arange(n)/n)/per; c+=n; q=st[(((t+ph)%1)*8).astype(int)]; u=g.random(n)<share; P=GP[grp[s]]
        for a in range(8):
            j=i[u&(q==a)]; pool=P[has[P,a]] if kind=="signs" else P[th[P]==a]
            if len(j) and len(pool): W[j]=g.choice(pool,len(j))
    return W
REAL=Z(tW)
def job2(a): g=np.random.default_rng([a[0],int(a[1]*100),int(a[2]),len(a[3]),len(a[4]),int(a[5])]); return a[1:],verdict2(*Z(plant(*a[1:],g)),150,g)
def fa2(k): g=np.random.default_rng([9,k]); return verdict2(*Book(*REAL).draw(g),150,g)
# ---- test 1
def near1(a,b):
    if abs(len(a)-len(b))>1 or a==b: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    if len(a)>len(b): a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
def mi(a,b): c=Counter(zip(a,b)); x=Counter(a); y=Counter(b); n=len(a); return sum(v/n*math.log(v*n/(x[i]*y[j])) for (i,j),v in c.items())
def text1(h):
    r=random.Random(5); o=defaultdict(list); G="ktpfKTPF"
    for i in range(N):
        L=[(j,k,l,b) for s,j,k,l,b in LN if s==i and k%2==h]; W=[w for x in L for w in x[2]]; n=len(W); c=Counter(W)
        o["word length"].append(np.mean([len(w) for w in W])); o["words per line"].append(np.mean([len(x[2]) for x in L]))
        pr=[(a==b) for x in L for a,b in itertools.combinations(x[2],2)]; o["same word twice in a line"].append(np.mean(pr))
        b=[x[2][0][0] in G for x in L if x[3]]; o["gallows at paragraph start"].append(np.mean(b) if len(b)>=2 else np.nan)
        A,B=zip(*[(a[-1],b[0]) for x in L for a,b in zip(x[2],x[2][1:])]); B=list(B); m=mi(A,B); o["end-to-start link"].append(m-np.mean([mi(A,r.sample(B,len(B))) for _ in range(40)]))
        nc=[];le=[]
        for j in {x[0] for x in L}:
            w=[]; pl=None; ot=[x[2] for x in L if x[0]!=j]
            for x in L:
                if x[0]!=j: continue
                for a in x[2]: nc.append(any(near1(a,q) for q in w[-20:])); w.append(a)
                if pl and ot:
                    for a in x[2]: q=r.sample(ot,min(8,len(ot))); f=lambda z:np.mean([a==y or near1(a,y) for y in z]); le.append(f(pl)-np.mean([f(z) for z in q]))
                pl=x[2]
        o["near-copies in last 20 words"].append(np.mean(nc)); o["lean on earlier line"].append(np.mean(le) if le else np.nan)
        lg=lambda a,b:math.lgamma(a+1)-math.lgamma(b+1)-math.lgamma(a-b+1); k=100; o["word variety per 100"].append(sum(1-(math.exp(lg(n-v,k)-lg(n,k)) if n-v>=k else 0) for v in c.values()))
        for t,q in (("line first signs",lambda l:l[0][0]),("line last signs",lambda l:l[-1][-1])):
            c_=Counter(q(x[2]) for x in L); o[t].append([math.sqrt(c_[s]/len(L)) for s in SG+["f"]])
    a=tH==h; X=csr_matrix((np.ones(a.sum()),(tS[a],tW[a])),(N,len(ty))).toarray(); o["words on no other sheet"]=(X*((X>0).sum(0)==1)).sum(1)/X.sum(1)
    return {k:np.array(v,float) for k,v in o.items()},X
gp=lambda a,b:(a-b+90)%180-90
def cm(v): return np.degrees(np.angle(np.exp(2j*np.radians(np.array(v))).mean()))/2
PEN={"pen angle":lambda p:F[p]["text"][0] if F[p].get("text") and F[p]["text"][1]>=1.25 else None,"thick-thin":lambda p:np.log(F[p]["text"][1]) if F[p].get("text") else None,"ink darkness":lambda p:F[p].get("dk"),"stroke width":lambda p:F[p].get("ink"),"writing height":lambda p:F[p].get("H"),"slant":lambda p:K[p]["slant"],"word width":lambda p:K[p]["ww"]}
def pen():
    o={}
    for t,f in PEN.items():
        y=[]
        for s in SH:
            v=[]
            for p in s["pages"]:
                try: x=f(p)
                except KeyError: x=None
                if x is not None: v.append(x)
            y.append((cm(v) if t=="pen angle" else np.mean(v)) if v else np.nan)
        y=np.array(y)
        if t=="pen angle":
            for k in set(grp): i=np.where((grp==k)&np.isfinite(y))[0]; y[i]=gp(y[i],cm(y[i])) if len(i) else y[i]
        o[t]=y
    return o
QS=[np.where(grp==k)[0] for k in sorted(set(grp)) if sum(grp==k)>2]; AL=np.concatenate(QS)
fol=np.array([np.mean(s["fol"]) for s in SH])
def inn(y,ok,cov=None):
    y=np.array(y,float).reshape(N,-1); z=np.zeros_like(y)
    c=None if cov is None else inn(cov,ok)
    for i in QS:
        i=i[ok[i]]
        if len(i)>2: z[i]=y[i]-y[i].mean(0)
    if c is not None: z-=c@np.linalg.lstsq(c,z,rcond=None)[0]
    return z
def test1(h,n=10000,cov=None,seed=0):
    """h makes the line, the other half is measured. Returns r (or root of explained share for sign lists), p, and corrected p"""
    g=np.random.default_rng([1,h,seed]); pos=place(REAL[h]); ms,X=text1(1-h); ms.update(pen()); R=np.array([np.arange(N)]*(n+1))
    for k in range(1,n+1):
        for i in QS: R[k,i]=g.permutation(i)
    keys=list(ms); st=np.zeros((n+1,len(keys)+1)); r=[]
    for m,k in enumerate(keys):
        y=ms[k].reshape(N,-1); ok=np.isfinite(y).all(1); Y=inn(np.where(ok[:,None],y,0),ok,cov); x=inn(pos,ok,cov)[:,0]
        # shuffle the measure against place; sheets without the measure are left out of the shuffle
        E=np.tile(np.arange(N),(n+1,1))
        for q in QS:
            q=q[ok[q]]; rr=np.argsort(np.argsort(R[:,q],1),1); E[:,q]=q[rr]
        E[0]=np.arange(N); a=(x[E]@Y); st[:,m]=(a**2).sum(1)/((x**2).sum()*(Y**2).sum()); r.append((math.sqrt(st[0,m])*(np.sign(a[0,0]) if Y.shape[1]==1 else 1),int(sum(ok[AL]))))
    # new words: not seen on any sheet earlier on the line; done again in each shuffle
    s=X.sum(1); H=X>0; o0=np.argsort(pos); rk=np.arange(N); nn=min(n,2000)
    def new(perm):   # perm: sheet standing at each sheet's place
        o=perm[o0]; first=np.argmax(H[o],0); a=np.zeros(N); np.add.at(a,first,X[o][first,np.arange(X.shape[1])]*H.any(0)); y=np.zeros(N); y[o0]=a/s[o]; ok=np.ones(N,bool); y=inn(y,ok,cov)[:,0]; x=inn(pos,ok,cov)[:,0]; return y@x/np.sqrt((x@x)*(y@y))
    v=np.array([new(R[k]) for k in range(nn+1)]); c=v[1:].mean(); st[:nn+1,-1]=(v-c)**2; st=st[:nn+1] if nn<n else st; r.append((v[0],len(AL))); keys.append("new words (chance %+.2f)"%c)
    rkp=lambda a:np.array([np.searchsorted(np.sort(-a[1:,m]),-a[:,m]+1e-12,side="right") for m in range(a.shape[1])]).T/len(a); P=np.maximum(rkp(st),1/len(st)); mn=P[1:].min(1)
    return keys,r,P[0],np.array([(1+np.sum(mn<=p))/(1+len(mn)) for p in P[0]]),np.quantile(mn,.05),ms,pos
def power1(res,g,n=400):
    """true drift added to the measure's own shuffled leftovers (both halves moved together); found = corrected bar in both halves"""
    from scipy.stats import t as Td
    out={}
    for r in (.3,.5,.7):
        hit=[];one=[]
        for k in res[0][5]:
            Y=[inn(np.where(np.isfinite(q[5][k].reshape(N,-1)),q[5][k].reshape(N,-1),0),np.isfinite(q[5][k].reshape(N,-1)).all(1)) for q in res]
            if Y[0].shape[1]>1: continue
            x=[inn(q[6],np.ones(N,bool))[:,0] for q in res]; tr=x[0]+x[1]; df=len(AL)-len(QS)-1; c=[Td.ppf(1-q[4]/2,df) for q in res]; c=[a/math.sqrt(df+a*a) for a in c]
            for _ in range(n//10):
                e=np.arange(N)
                for i in QS: e[i]=g.permutation(i)
                f=[abs(np.corrcoef((math.sqrt(1-r*r)*y[e,0]/y[AL].std()+r*tr/tr[AL].std())[AL],a[AL])[0,1])>=b for y,a,b in zip(Y,x,c)]; hit.append(all(f)); one.append(f[0])
        out[r]=(np.mean(one),np.mean(hit))
    return out
# ---- test 4
def dist(X,I,J): v=lambda I:X[I].var(0,ddof=1).sum()/len(I); return max(((X[I].mean(0)-X[J].mean(0))**2).sum()-v(I)-v(J),0)
def close4(z,h):
    """noise taken out. ends/(end to middle + middle to end): straight line 1, half circle .71, closed 0. (a) ends = 8 outermost sheets, (b) ends = A plants and bathing by name, middle = all other sheets"""
    X=z[1-h][:,:n2]; o=np.argsort(place(z[h])); m=N//2; s=lambda I,J,M_:math.sqrt(dist(X,I,J))/max(math.sqrt(dist(X,I,M_))+math.sqrt(dist(X,M_,J)),1e-9)
    mid=np.setdiff1d(np.arange(N),np.r_[iA,iB]); return s(o[:8],o[-8:],o[m-4:m+4]),s(iA,iB,mid)
def arc(B,deg,g):
    """the same amount of drift, bent into an arc; second direction = strongest leftover direction. Sheets keep their real place along the way"""
    d=B.c-B.c.mean(0); tot=(d**2).sum(); e1=np.linalg.svd(d,full_matrices=False)[2][0]; w=B.L[:,-1]-e1*(e1@B.L[:,-1]); e2=w/np.linalg.norm(w); a=np.radians(deg)*(np.clip(B.p,0,1)-.5); q=np.c_[np.sin(a),np.cos(a)]; q-=q.mean(0); q*=math.sqrt(tot/(q**2).sum()); c=B.c; B.c=c.mean(0)+q@np.array([e1,e2]); z=B.draw(g); B.c=c; return z
def main():
    g=np.random.default_rng(26); pr=lambda *a:print(*a,flush=True); pl=[place(REAL[h]) for h in (0,1)]; an=np.array([s["an"] for s in SH])
    pr(f"{N} sheets, {len(tW)} words, {n2} sign pairs, {len(SG)} signs: {' '.join(SG)}"); pr("place from half 1 against half 2: r %.3f, rank agreement %.3f; against the published place r %.3f %.3f"%(np.corrcoef(*pl)[0,1],np.corrcoef(*[np.argsort(np.argsort(p)) for p in pl])[0,1],np.corrcoef(pl[0],an)[0,1],np.corrcoef(pl[1],an)[0,1]))
    pr("\n== TEST 1, new drifts. r inside groups (label x picture kind), p, corrected p; left: line from odd lines, measured on even; right: swapped")
    for t,c in (("as written",None),("extra: today's page order also taken out",fol)):
        R=[test1(h,2000 if c is not None else 10000,cov=c) for h in (0,1)]; pr("--",t); 
        for m,k in enumerate(R[0][0]): pr(f"  {k:32s} n {R[0][1][m][1]:2d}  "+"   |   ".join(f"{q[1][m][0]:+.2f} p {q[2][m]:.4f} corr {q[3][m]:.3f}" for q in R)+("   PASS" if max(q[3][m] for q in R)<=.05 else ""))
        if c is None: pr("  planted drift, true r -> found in one half, found in both (corrected bar):",{k:tuple(round(float(x),2) for x in v) for k,v in power1(R,g).items()})
    pr("\n== TEST 2, slow waves, period 3 to 24 sheets, %d periods x %d signs"%(len(PER),len(SG)))
    for h in (0,1):
        o=np.argsort(pl[h]); Y=REAL[1-h][:,n2:]; t=top(waves(Y[o])); pr(f" half {h+1} makes the line: strongest single sign '{SG[t[2]]}' period {t[3]:.1f} sheets, explains {t[0]:.2f} of the leftovers; all signs together: period {t[4]:.1f}, {t[1]:.3f}")
        for sd in (2,4):
            z=np.array([top(waves(Y[np.argsort(np.argsort(np.argsort(pl[h]))+g.normal(0,sd,N))]))[:2] for _ in range(2000)]); pr(f"   nearby sheets swapped (reach about {sd} places): p single {pv(z[:,0],t[0]):.3f}, together {pv(z[:,1],t[1]):.3f}")
        for sh in ("smooth","groups"):
            z=null2(*REAL,h,2000,g,sh); pr(f"   made-up books, {'smooth drift' if sh=='smooth' else 'smooth drift + own mean of each group (extra)'}: p single {pv(z[:,0],t[0]):.3f}, together {pv(z[:,1],t[1]):.3f}   (their middle {np.median(z[:,0]):.2f}, {np.median(z[:,1]):.3f}; 95% mark {np.quantile(z[:,0],.95):.2f}, {np.quantile(z[:,1],.95):.3f})")
        # page by page, both orders inside the sheet
        for way in ("folded","across"):
            dev=[];
            for i,s in enumerate(SH):
                v=[]
                for j in range(len(s["pages"])):
                    a=(tS==i)&(tP==j)&(tH==1-h); W=tW[a]
                    if len(W)<10: continue
                    q=re.match(r"f(\d+)([rv])",s["pages"][j]); f=int(q[1]); two=len(s["fol"])>1 and f==max(s["fol"]); ac={(True,"v"):0,(False,"r"):1,(False,"v"):2,(True,"r"):3}[two,q[2]]
                    v.append((j if way=="folded" else ac,j,np.sqrt(np.asarray(M1[W].sum(0))[0]/Mall[W].sum())))
                v=[x[2] for x in sorted(v,key=lambda x:x[:2])]; v=np.array(v); dev.append(v-v.mean(0))
            def pg(o,Y):
                tt=np.concatenate([r+(np.arange(len(dev[i]))+.5)/len(dev[i]) for r,i in enumerate(o)]); return top(waves(np.vstack([Y[i]+dev[i] for i in o]),basis(tt)))
            t=pg(o,Y); B=Book(*REAL); z=[]
            for _ in range(300): q=B.draw(g); z.append(pg(np.argsort(place(q[h])),q[1-h][:,n2:])[:2])
            z=np.array(z); pr(f"   page by page, {way}: '{SG[t[2]]}' period {t[3]:.1f}, together {t[4]:.1f}; made-up books p {pv(z[:,0],t[0]):.3f}, {pv(z[:,1],t[1]):.3f}")
    with ProcessPoolExecutor(5) as ex:
        v=np.mean(list(ex.map(fa2,range(200),chunksize=5)),0); pr(" columns: single sign, both halves | + same sign and period | all signs, both halves | + same period | one half only: single, all"); pr("   false alarms, made-up books with no wave (200):",v.round(3))
        J=[(k,s,p,u,kd,w) for kd in ("signs","random words") for u,p in (("words",200),("words",1000),("words",5000),("sheets",4),("sheets",7),("sheets",12),("sheets",20)) for s in (.05,.1,.25) for w in (0,1) for k in range(30)]
        D=defaultdict(list); [D[a].append(b) for a,b in ex.map(job2,J,chunksize=6)]
        for a,b in D.items(): pr(f"   planted {a[3]:12s} {a[0]:.0%} of words, period {a[1]} {a[2]}, order {'a bit wrong' if a[4] else 'right'}:",np.mean(b,0).round(2))
    pr("\n== TEST 4, does the ring close? 1 = straight, .71 = half circle, .5 = two thirds of a circle, 0 = closed. (a) 8 outermost sheets, (b) A plants and bathing by name")
    for h in (0,1):
        r=close4(REAL,h); pr(f" half {h+1} makes the line: (a) {r[0]:.2f} (b) {r[1]:.2f}"); cut=None
        for sh in ("line","mix","smooth"):
            B=Book(*REAL,sh); z=np.array([close4(B.draw(g),h) for _ in range(2000)]); q=np.quantile(z,.05,0); cut=q if sh=="line" else np.minimum(cut,q) if sh=="mix" else cut
            pr(f"   made-up, {dict(line='straight line',mix='steady trade of A words for bathing words',smooth='smooth bend copied from the real book (not a no-ring test)')[sh]}: middle {np.median(z,0).round(2)}, lowest 5% {q.round(2)}, p {[round((1+sum(z[:,i]<=r[i]))/2001,3) for i in (0,1)]}")
        B=Book(*REAL,"line")
        for d in (60,120,180,240,300,330,360): 
            z=np.array([close4(arc(B,d,g),h) for _ in range(300)]); pr(f"   planted arc of {d} degrees: middle {np.median(z,0).round(2)}, 5 to 95% (b) {np.quantile(z[:,1],[.05,.95]).round(2)}, below both no-ring marks {np.mean(z<=cut,0).round(2)}, scores lower than the real book {np.mean(z<np.array(r),0).round(2)}")
    X=(REAL[0]+REAL[1])[:,:n2]/2; ks=[k for k in ("A-plants","A-jars","B-plants","B-stars","B-bathing")]; pr(" distances between kinds (noise out, whole sheets):"); 
    for a in ks: pr("  ",f"{a:10s}",[round(math.sqrt(dist(X,np.where(nm==a)[0],np.where(nm==b)[0])),2) if a!=b else 0 for b in ks])
if __name__=="__main__": main()
