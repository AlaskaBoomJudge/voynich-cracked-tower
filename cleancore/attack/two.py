"""Parts: thin (fair thinning), prof (question 1 by distance), jack (sheets), fakes, pages (6-8), nine, ten. python cleancore/attack/two.py part"""
import sys,re,itertools; sys.path[:0]=["cleancore/attack"]
import numpy as np; from collections import Counter,defaultdict; from concurrent.futures import ProcessPoolExecutor
import build; from meas import *
part=sys.argv[1] if __name__=="__main__" else ""
def eff(o,mu,k): return o-mu if k in REL else 100*(o/max(mu,1e-9)-1)
def quick(t,m,kind,R,r,q1=True):
    pos=np.where(m)[0];g={"page":t.pg,"line":t.ln,"page+place":t.pg*100+t.place()}[kind][pos];P={d:adj(t,m,d) for d in range(1,6)};one=np.ones(t.sh.max()+1);C=pairs40(t,m) if q1 else None
    f=lambda v:{**stats(t,m,v,P,one),**({"crowd":crowd(t,m,v,C,one)} if q1 else {})};O=f(t.id);Z=[f(shuffle(t,pos,g,r)) for _ in range(R)];n=len(P[1]),len(P[2])
    return {k:(eff(O[k],np.mean([z[k] for z in Z]),k),(1+sum(abs(z[k]-np.mean([y[k] for y in Z]))>=abs(O[k]-np.mean([y[k] for y in Z]))-1e-9 for z in Z))/(R+1)) for k in O},n
def fairthin(t,r):
    """same number of lines per page as in the core, taken from ALL lines; two words dropped from one random end (or one each): edges stay in"""
    m=np.zeros(len(t.ok),bool);top=np.array(["T" in x["why"] for x in t.t])
    for p in range(t.pg.max()+1):
        i=np.where(t.pg==p)[0];L=np.unique(t.ln[i]);k=len(np.unique(t.ln[i][~top[i]]))
        for l in r.choice(L,k,False):
            j=np.where(t.ln==l)[0];c=r.integers(2);m[j[2:] if c==0 else j[:-2]]=1
    k=m&t.ok;d=int(k.sum()-t.core.sum()) # drop some more words at random runs (drawings, unsure) to reach the core's size
    while d>0:
        a=r.integers(len(k)-3);z=k[a:a+2].sum()
        if z: k[a:a+2]=0;d-=z
    return k
def tjob(a):
    al,kind,s=a;t=T(build.load(),al);r=np.random.default_rng(s);m=t.core if s==0 else fairthin(t,r);o,n=quick(t,m,kind,199 if s==0 else 99,r);return a,o,n,int(m.sum())
def tail(P): print(P,flush=True)
if part=="thin":
    J=[(al,k,s) for al in"LU" for k in("page","line") for s in range(31)]
    with ProcessPoolExecutor(6) as ex: R=list(ex.map(tjob,J))
    for al in "LU":
        for k in("page","line"):
            X=[x for x in R if x[0][:2]==(al,k)];c=X[0];Z=X[1:];print(al,"shuffle inside",k,"| core words",c[3],"pairs",c[2],"| fair thin words",np.mean([z[3] for z in Z]).round(),"pairs",np.mean([z[2] for z in Z],0).round())
            for q in c[1]: v=np.array([z[1][q][0] for z in Z]);print(f"   {q:6s} core {c[1][q][0]:+7.3g} (p {c[1][q][1]:.3f})  thinned {v.mean():+7.3g} [{v.min():+.3g}, {v.max():+.3g}] sd {v.std():.3g}  share of draws p<=.005/.05: {np.mean([z[1][q][1]<=.0101 for z in Z]):.2f} / {np.mean([z[1][q][1]<=.05 for z in Z]):.2f}; core above {np.mean(v<c[1][q][0]):.2f}")
if part=="prof":
    for rd in("ZL","IT"):
      for al in "LU":
        t=T(build.load(rd),al)
        for nm in("full","core","strict"):
            m=masks(t)[nm];pos=np.where(m)[0];nb=t.bl.max()+1
            # expected share of one-sign-apart pairs from the same two heights on OTHER pages: same sheet, and same block
            HS=np.zeros((2,nb,10,10,2));B=[(1,10),(11,20),(21,40),(41,80),(81,160),(161,400)];S=np.zeros((t.sh.max()+1,len(B),3,2));rk=np.arange(len(t.ok))
            for b in range(nb):
                i=pos[t.bl[pos]==b];E=(t.E[np.ix_(t.id[i],t.id[i])]>0)&(t.id[i][:,None]!=t.id[i]);dp=t.pg[i][:,None]!=t.pg[i];ss=t.sh[i][:,None]==t.sh[i];h=t.h[i]
                X=np.zeros((2,10,10))
                for z,M in enumerate((dp&ss,dp&~ss)):
                    for h1 in range(10):
                        for h2 in range(10): Q=M[np.ix_(h==h1,h==h2)];X[z,h1,h2]=E[np.ix_(h==h1,h==h2)][Q].mean() if Q.any() else np.nan
                D=abs(i[:,None]-i);up=np.triu(~dp,1)
                for k,(lo,hi) in enumerate(B):
                    y,x=np.where(up&(D>=lo)&(D<=hi));gd=np.isfinite(X[0,h[y],h[x]]+X[1,h[y],h[x]]);y=y[gd];x=x[gd]
                    for z in range(2): np.add.at(S[:,k,1+z,0],t.sh[i[y]],X[z,h[y],h[x]])
                    np.add.at(S[:,k,0,0],t.sh[i[y]],E[y,x]);np.add.at(S[:,k,0,1],t.sh[i[y]],1)
            r=np.random.default_rng(1);ok=np.where(S[:,0,0,1]>0)[0];f=lambda w:100*(S[w][:,:,0,0].sum(0)/S[w][:,:,1:,0].sum(0).T-1);o=f(ok);bt=np.array([f(np.concatenate([r.choice(x,len(x)) for x in[ok[[t.bl[t.sh==s][0]==b for s in ok]] for b in range(nb)]])) for _ in range(400)])
            print(rd,al,nm,"extra one-sign-apart pairs, %, same page against the same heights on other pages");[print("   other pages of",["the same sheet","other sheets"][z]," ".join(f"{lo}-{hi}: {o[z,k]:+.1f} [{np.percentile(bt[:,z,k],2.5):+.1f},{np.percentile(bt[:,z,k],97.5):+.1f}]" for k,(lo,hi) in enumerate(B))," near(1-20) minus far(81+): %+.1f [%+.1f,%+.1f]"%(lambda q:(q(o[z]),*np.percentile([q(x[z]) for x in bt],[2.5,97.5])))(lambda x:(x[0]+x[1])/2-(x[4]+x[5])/2)) for z in range(2)]
if part=="jack":
    for al in "LU":
        t=T(build.load(),al);m=t.core;r=np.random.default_rng(5);pos=np.where(m)[0];g=(t.pg*100+t.place())[pos];P={d:adj(t,m,d) for d in range(1,6)};C=pairs40(t,m);V=[t.id]+[shuffle(t,pos,g,r) for _ in range(20)];S=t.sh.max()+1;nm={s:x["s"] for s,x in zip(t.sh,t.t)}
        def f(w): Z=[{**stats(t,m,v,P,w),"crowd":crowd(t,m,v,C,w)} for v in V];return {k:eff(Z[0][k],np.mean([z[k] for z in Z[1:]]),k) for k in Z[0]}
        A=f(np.ones(S));J=[f(np.where(np.arange(S)==s,0.,1.)) for s in range(S)];one=[f(np.where(np.arange(S)==s,1.,0.)) for s in range(S)]
        for k in("crowd","mi","q","len","a2"): v=[j[k] for j in J];print(al,k,f"all {A[k]:+.3g}; one sheet left out {min(v):+.3g} (without {nm[int(np.argmin(v))]}) to {max(v):+.3g} (without {nm[int(np.argmax(v))]}); sheets above zero alone {sum(o[k]>0 for o in one)} of {S}")
def fk(a):
    src,k,al=a
    import run as RR
    try:
        if src=="V": tk=[x for x in build.load() if x["b"] in("A plants","B stars")]
        elif src=="Vplain": tk=build.load()
        elif src.startswith("r3:"): tk=RR.contest([f"battle/round3/texts/{src[3:]}.{z}.txt" for z in("A1","A2","B1","B2")],k)
        else: tk=RR.tokens(src)
        t=T(tk,al);m=t.core;return a,run(t,m,"page+place",199,3,40,True),int(m.sum())
    except Exception as e: return a,repr(e)[:90],0
if part=="fakes":
    sys.path[:0]=["cleancore"];J=[(s,0,"L") for s in["V","Vplain","fake skribe 0","fake skribe 1","fake skribe 2","fake Markelov 0","fake letter chain 0","fake drift wheel 0","fake self-copier 1","fake self-copier 2","fake self-copier 3","Latin in Naibbe cipher","ms salamanca","ms vienna4135","ms vienna2875","ms herne3093","book latin_platearius_practica","book german","book castilian_lapidario_alfonso_x"]]+[("r3:"+s,0,"L") for s in("grille","grille_pub","line1","line2","line2_pub","line3","line4")]
    with ProcessPoolExecutor(6) as ex:
        for a,o,n in ex.map(fk,J): print(f"{a[0]:34s} core {n}",o if isinstance(o,str) else " ; ".join(f"{k} {o[k][0]:+.3g} (p {o[k][1]:.3f}; {o[k][2]:+.3g}..{o[k][3]:+.3g})" for k in("crowd","mi","q","len","a2")),flush=True)
def vec(t,G):
    s=t.big;X=np.zeros((len(G),s.shape[1]))
    for i,g in enumerate(G): c=s[t.id[g]].sum(0);X[i]=np.sqrt(c/max(c.sum(),1))
    return X
def big(t):
    d={};R=[]
    for i,w in enumerate(t.V): z="^"+w+"$";R+=[(i,d.setdefault(z[k:k+2],len(d))) for k in range(len(z)-1)]
    t.big=np.zeros((len(t.V),len(d)));np.add.at(t.big,tuple(np.array(R).T),1)
def cs(A,B): A=A-A.mean(0);B=B-B.mean(0);return (A/np.linalg.norm(A,axis=1,keepdims=True))@(B/np.linalg.norm(B,axis=1,keepdims=True)).T
def flip(x,R=20000): x=np.array(x);r=np.random.default_rng(0);S=np.array(list(itertools.product([-1,1],repeat=len(x)))) if len(x)<15 else r.choice([-1,1],(R,len(x)));return (S@x>=x.sum()-1e-9).mean()
if part=="pages":
    for rd in("ZL","IT"):
     for al in "LU":
      for nm in("full","core","strict"):
        t=T(build.load(rd),al);big(t);m=masks(t)[nm];lab=lambda k:np.array([x[k] for x in t.t]);sh,pg,bl,lf,sd=map(lab,("s","p","b","leaf","side"));odd=t.l%2;print("==",rd,al,nm)
        six=[];sev=[];
        for b in("A plants","B plants","B bathing","B stars","A jars"):
            pp=[p for p in dict.fromkeys(pg[bl==b]) if min(((pg==p)&m&(odd==0)).sum(),((pg==p)&m&(odd==1)).sum())>=8]
            for how in("halves","odd/even lines"):
                G=[np.where((pg==p)&m)[0] for p in pp];a=[g[:len(g)//2] if how=="halves" else g[odd[g]==0] for g in G];c=[g[len(g)//2:] if how=="halves" else g[odd[g]==1] for g in G]
                if how=="halves":pass
                E=cs(vec(t,a),vec(t,c));s=np.array([sh[pg==p][0] for p in pp]);q=np.array([x[0] for x in s]);dg=np.eye(len(pp),dtype=bool);same=(s[:,None]==s)&~dg;qu=(q[:,None]==q)&~same&~dg
                x=[(E[np.ix_(s==u,s==u)][np.eye((s==u).sum(),dtype=bool)].mean()-E[s==u][same[s==u]].mean()) for u in dict.fromkeys(s) if (s==u).sum()>1];y=[E[(s==u)][dg[s==u]].mean()-E[s==u][qu[s==u]].mean() for u in dict.fromkeys(s) if qu[s==u].any()];six.append((how,b,x,y))
            # 7
            U_=[u for u in dict.fromkeys(sh[bl==b]) if min(((sh==u)&m&(lf==k)).sum() for k in(0,1))>=30];q=np.array([u[0] for u in U_])
            if len(U_)>2:
                E=cs(vec(t,[np.where((sh==u)&m&(lf==0))[0] for u in U_]),vec(t,[np.where((sh==u)&m&(lf==1))[0] for u in U_]));E=(E-E.mean())
                sev.append((b,U_,q,E))
        for how in("halves","odd/even lines"):
            x=sum([z[2] for z in six if z[0]==how],[]);y=sum([z[3] for z in six if z[0]==how],[]);print(f"  6 {how}: own page minus other pages of the same sheet {np.mean(x):+.3f} ({sum(v>0 for v in x)} of {len(x)} sheets, p {flip(x):.4f}); minus same-quire other sheets {np.mean(y):+.3f} (p {flip(y):.4f}) | by block "+", ".join(f"{z[1]} {np.mean(z[2]):+.2f}" for z in six if z[0]==how))
        r=np.random.default_rng(2);ob=0;Z=np.zeros(9999);tot=0;line=[];nx=[]
        for b,U_,q,E in sev:
            bb=[];zz=np.zeros(9999);n=0
            for u in np.unique(q):
                i=np.where(q==u)[0]
                if len(i)<2: continue
                e=E[np.ix_(i,i)];n+=len(i);bb.append(np.trace(e)-(e.sum()-np.trace(e))/(len(i)-1));P=np.argsort(r.random((9999,len(i))),1);s=e[np.arange(len(i)),P].sum(1);zz+=s-e.sum()/len(i)
                ob+=np.trace(e)-e.sum()/len(i)
                k=len(i);nx+=[e[j,j]-np.mean([e[j,h] for h in(j-1,j+1) if 0<=h<k]+[e[h,j] for h in(j-1,j+1) if 0<=h<k]) for j in range(k)]
            tot+=n;Z+=zz;line.append(f"{b} {sum(bb)/max(n,1):+.2f}/{n}")
        print(f"  7 partner leaf against other sheets of the SAME quire: p {(1+(Z>=ob-1e-9).sum())/10000:.4f} | gain per block/sheets: {', '.join(line)} | against the next sheet in the nest only: {np.mean(nx):+.3f}, {sum(v>0 for v in nx)} of {len(nx)}, p {flip(nx):.4f}")
        # 8: six thirds of every star leaf
        S6=[u for u in dict.fromkeys(sh[bl=="B stars"])];K=[(u,k) for u in S6 for k in(0,1) if min(((sh==u)&m&(lf==k)&(sd==v)).sum() for v in "rv")>=24];TH=[]
        for v in "rv":
            for c in range(3): TH.append(vec(t,[(lambda g:g[len(g)*c//3:len(g)*(c+1)//3])(np.where((sh==u)&m&(lf==k)&(sd==v))[0]) for u,k in K]))
        su=np.array([u for u,_ in K]);n=len(K);M=np.zeros((6,6))
        for a in range(6):
            for c in range(6):
                if a!=c: E=cs(TH[a],TH[c]);M[a,c]=np.trace(E)/n-E[su[:,None]!=su].mean()
        E=cs(TH[2],TH[3]);own=[np.mean([E[i,i] for i in range(n) if su[i]==u]) for u in S6];sw=[np.mean([E[i,j] for i in range(n) for j in range(n) if i!=j and su[i]==u==su[j]]) if (su==u).sum()>1 else np.nan for u in S6]
        nk=["fr head","fr mid","fr foot","bk head","bk mid","bk foot"];print(f"  8 leaves {n}: foot-front/head-back {M[2,3]:+.2f}; all pairs of thirds:"," ".join(f"{nk[a]}~{nk[c]} {M[a,c]:+.2f}" for a in range(6) for c in range(a+1,6)))
        print("     own leaf minus partner leaf of the same sheet:",f"{np.nanmean(np.array(own)-sw):+.2f}, {sum(o>s for o,s in zip(own,sw))} of {np.isfinite(sw).sum()} sheets")
def nine(t,m,r,R=30,B=200):
    a=adj(t,m,1);e=[w[-2:] for w in t.V];c=Counter(e[i] for i in t.id[m]);top={x:i for i,(x,_) in enumerate(c.most_common(25))};ec=np.array([top.get(x,25) for x in e]);x=ec[t.id[a]];y0=ec[t.id[a+1]];g=np.unique(np.c_[t.pg[a],t.b[t.id[a+1]],t.r[a+1]==0],axis=0,return_inverse=True)[1].ravel();o0=np.lexsort((np.arange(len(g)),g));S=t.sh.max()+1;sh=t.sh[a]
    def tb(y): return np.bincount(sh*676+x*26+y,minlength=S*676).reshape(S,26,26).astype(float)
    Y=[tb(y0)]
    for _ in range(R): y=y0.copy();y[o0]=y0[np.lexsort((r.random(len(g)),g))];Y.append(tb(y))
    Y=np.array(Y);D=~np.eye(26,dtype=bool);D[25,25]=1
    def f(w):
        Q=np.tensordot(w,Y,(0,1));N=Q[0].sum();mu=Q[1:].mean(0);
        def sc(O,E): # different endings only: chance table fitted to the row and column sums of the different-ending cells
            O=O*D;E=E*D+1e-6*D
            for _ in range(25): E=E*(O.sum(1)/np.maximum(E.sum(1),1e-9))[:,None];E=E*(O.sum(0)/np.maximum(E.sum(0),1e-9))
            return 1000*((O*np.log2((O+1)/(E+1)))[D]).sum()/N
        return sc(Q[0],mu)-np.mean([sc(Q[1+k],(mu*R-Q[1+k])/(R-1)) for k in range(R)])
    o=f(np.ones(S));h=[]
    for _ in range(B): z=np.zeros(S);u=r.permutation(S)[:S//2];z[u]=1;h.append((f(z)-f(1-z))/2)
    return o,np.std(h),len(a) # half against half: error of the whole
def njob(a):
    nm,al,mk=a;sys.path[:0]=["cleancore"]
    import run as RR
    t=T(build.load(nm) if nm in("ZL","IT") else RR.tokens(nm),al);return a,nine(t,t.core if mk=="core" else t.ok,np.random.default_rng(3),B=40)
if part=="nine":
    import run as RR
    sys.path[:0]=["cleancore"]
    J=[(n,al,k) for n in("ZL","IT") for al in"LU" for k in("full","core")]+[(n,"L","core") for n in RR.REAL]+[("ms vienna4135","L","full"),("fake skribe 0","L","core"),("fake self-copier 1","L","core")]
    with ProcessPoolExecutor(6) as ex:
        for a,o in ex.map(njob,J): print(*a,"%.1f error %.1f pairs %d"%o,flush=True)
if part=="ten":
    # own version: rare kinds (2-10 uses in a block); pairs of kinds sharing 2+ sheets, against what the sheet-to-sheet sharing alone predicts
    r=np.random.default_rng(4);t=T(build.load())
    def tab(m):
        o=[]
        for b in range(t.bl.max()+1):
            i=np.where(m&(t.bl==b))[0];x,c=np.unique(t.id[i],return_inverse=True,return_counts=True)[1:];k=((c>=2)&(c<=10))[x];s=np.unique(t.sh[i],return_inverse=True)[1];M=np.zeros((s.max()+1,len(c)));M[s[k],x[k]]=1;o.append((M[:,c>1] if 0 else M[:,M.sum(0)>0],s[k],x[k],len(c)))
        return o
    def st(L):
        a=e=0
        for M in L: K=M@M.T;np.fill_diagonal(K,0);f=M.sum(1);X=np.outer(f,f);np.fill_diagonal(X,0);X*=K.sum()/max(X.sum(),1);a+=(K*(K-1)/2).sum()/2;e+=(X**2/2).sum()/2
        return 100*(a/e-1)
    def deal(A):
        o=[]
        for M,s,x,n in A: Q=np.zeros((len(M),n));Q[r.permutation(s),x]=1;o.append(Q[:,Q.sum(0)>0])
        return o
    def plant(L,f,g):
        o=[]
        for M in L:
            M=M.copy();c=M.sum(0);i=np.where(c>=2)[0];i=r.permutation(i)[:int(f*len(i))];i=i[np.argsort(c[i],kind="stable")]
            for k in range(0,len(i)-g+1,g): M[:,i[k:k+g]]=M[:,i[k]][:,None]
            o.append(M)
        return o
    for nm in("full","core"):
        A=tab(masks(t)[nm]);Z=np.array([st(deal(A)) for _ in range(300)]);O=st([a[0] for a in A]);line=np.percentile(Z,99.5);print(f"{nm}: {O:+.2f}% against dealt {Z.mean():+.2f}% sd {Z.std():.2f}, p {(1+(Z>=O).sum())/301:.3f}; needs {line:+.2f}% to pass; rare kinds on 2+ sheets {sum((a[0].sum(0)>1).sum() for a in A)}")
        for g in(2,5,20):
            for f in(.1,.3,1.): v=np.array([st(plant(deal(A),f,g)) for _ in range(60)]);print(f"   planted: {f:.0%} of the rare kinds travel in groups of {g}: {v.mean():+.2f}%, found {np.mean(v>line):.0%}")
if part=="five":
    for rd in("ZL","IT"):
      for al in "LU":
        t=T(build.load(rd),al)
        for nm in("full","core"):
          for kind in("page+place","line"):
            m=masks(t)[nm];r=np.random.default_rng(6);pos=np.where(m)[0];g=(t.pg*100+t.place() if kind!="line" else t.ln)[pos];S=t.sh.max()+1;V=[t.id]+[shuffle(t,pos,g,r) for _ in range(100)];X=np.zeros((4,101,S))
            for d in(1,2,3): a=adj(t,m,d);X[d]=[np.bincount(t.sh[a],t.E[v[a],v[a+d]]>0,S) for v in V]
            f=lambda w:[100*(X[d][0]@w/(X[d][1:]@w).mean()-1) for d in(1,2,3)];o=f(np.ones(S));B=[]
            for _ in range(2000):
                w=np.zeros(S)
                for b in range(t.bl.max()+1): s=np.unique(t.sh[t.bl==b]);w+=np.bincount(r.choice(s,len(s)),minlength=S)
                x=f(w);B.append((x[1]-x[0],x[1]-x[2]))
            print(rd,al,nm,kind,"one/two/three apart",*["%+.1f"%x for x in o],"| two minus one %+.1f [%+.1f,%+.1f]"%(o[1]-o[0],*np.percentile([b[0] for b in B],[2.5,97.5])),"| two minus three %+.1f [%+.1f,%+.1f]"%(o[1]-o[2],*np.percentile([b[1] for b in B],[2.5,97.5])))
