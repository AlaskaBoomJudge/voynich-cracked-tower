"""(b)+(e) redraws done again with own code: 12 seeds x 5,000. Sheet swings: x1 as in the battle; x1.41 = the textbook size, because 8 of 12 (or 2 of 3) sheets drawn WITHOUT putting back swing only 1/1.41 as much as 12 new sheets would."""
from ajlib import *; import sys
from concurrent.futures import ProcessPoolExecutor
SUB,ZE=ld("round3/judge1_redraw.pkl"); D2=ld("round3/judge2_main.pkl")
S={};S3={}
for r in RS:
    ks=[k for a,k in ZE if a==r]
    for i in RK: x=np.array([pt(marks(SUB[i,r,k],r,ZE[r,k])) for k in ks]); S3[i,r]=x; x=x.mean(1); S[i,r]=x-x.mean(0)
n34=len(A34); COL=np.cumsum([0]+[len(T34[k]) for k in KK]); N,SEEDS=5000,12
AC={(i,r):(np.array([[x[1] for x in o] for o in D2[i,r]["plain"]]),np.array([x[2] for x in D2[i,r]["plain"][0]],float)) for i in RK for r in RS}
PP={r:np.array([P[i,r] for i in RK]) for r in RS}; SS={r:np.array([S[i,r] for i in RK]) for r in RS}
def rank_all(O,ls):
    n=len(RK); R=np.zeros((len(O),n)); C=np.zeros(n)
    for j,l in enumerate(ls):
        m=np.array([AU.get(i)!=l for i in RK]); x=-O[:,m,j]; a=np.argsort(np.argsort(x,1,kind="stable"),1); R[:,m]+=1+a*(n-1)/(m.sum()-1); C+=m
    return R/C
def one(a):
    """-> score34, rank, det for one seed. tests/texts/sheets switch the three sources of luck on and off"""
    seed,scale,tests,texts,keep,full=a; g=np.random.default_rng(1000+seed); w34=np.zeros((N,n34))
    if tests:
        for c,d in zip(COL,COL[1:]): w34[:,c:d]=g.multinomial(d-c,np.full(d-c,1/(d-c)),size=N)/(d-c)/len(KK)
    else: w34[:]=W34["A1"]
    names={l:sorted({KEY[r][j] for r in RS for j in USE[r][l] if keep is None or KEY[r][j] in keep[r]}) for l in LS}; nw={l:g.multinomial(len(v),np.full(len(v),1/len(v)),size=N) for l,v in names.items()}
    s=np.zeros((N,len(RK))); O=np.zeros((N,len(RK),len(LS))); det=np.zeros((N,len(RK)))
    for r in RS:
        T_=len(KEY[r]) if full else n34; dr=g.integers(SS[r].shape[1],size=N); LW=[]
        if full:
            for l in LS:
                w=np.zeros((N,T_)); 
                for q,t in enumerate(names[l]):
                    if t in IX[r] and (keep is None or t in keep[r]): w[:,IX[r][t]]=nw[l][:,q]
                LW.append(w/w.sum(1,keepdims=True))
        for a_,i in enumerate(RK):
            if not full and i not in("kestrel","skribe"): continue
            tw=g.multinomial(40,np.full(40,1/40),size=N)/40 if texts else np.full((N,40),1/40); q=tw@PP[r][a_][:,:T_]+scale*SS[r][a_][dr][:,:T_]; s[:,a_]+=25*(q[:,:n34]*w34).sum(1)
            if full:
                for j in range(len(LS)): O[:,a_,j]+=25*(q*LW[j]).sum(1)
        if full:
            n=len(AC["drift",r][1]); m=n if scale==1 else n-1; sh=g.integers(n,size=(N,m))   # n-1 draws from n sheets give the unbiased spread
            for a_,i in enumerate(RK):
                x,w=AC[i,r]; t=(g.multinomial(len(x),np.full(len(x),1/len(x)),size=N)/len(x))@x; det[:,a_]+=25*(np.take_along_axis(t,sh,1)*w[sh]).sum(1)/w[sh].sum(1)
    return s,(rank_all(O,LS) if full else None),det,(O if full else None)
def show(name,x): k,q=RK.index("kestrel"),RK.index("skribe"); d=x[...,k]-x[...,q]; f=(d>0).mean(1)*100; print(f"{name:62s} lead {d.mean():+.2f} [{np.percentile(d,2.5):+.1f} to {np.percentile(d,97.5):+.1f}] ahead {100*(d>0).mean():.1f}%, seeds {f.min():.1f} to {f.max():.1f}",flush=True)
def ties(name,b,sign,mean):
    """b: redraws x programs"""
    o=sorted(range(len(RK)),key=lambda i:sign*mean[i]); W=np.array([[((sign*b[:,a]<sign*b[:,c]).mean()+.5*(b[:,a]==b[:,c]).mean()) if a!=c else .5 for c in o] for a in o]); pl=np.argsort(np.argsort(sign*b,1),1)+1
    print(f"\n## {name}: place | first in % | keeps exactly this place in % | 95% range of places | cannot be told from (under 95%)")
    for p,a in enumerate(o): x=pl[:,a]; print(f"{p+1:2d} {RK[a]:13s} {mean[a]:6.2f} | {100*(x==1).mean():5.1f} | {100*(x==p+1).mean():4.0f} | {int(np.percentile(x,2.5))} to {int(np.percentile(x,97.5))} | "+", ".join(f"{RK[o[c]]} {100*max(W[p,c],W[c,p]):.0f}" for c in range(len(o)) if c!=p and max(W[p,c],W[c,p])<.95))
    x=(np.diff(b[:,o]*sign,axis=1)>0); print("   whole order of places 4 to 11 holds in %.1f%% of redraws; the same eight programs fill 4 to 11 in %.0f%%"%(100*x[:,3:10].all(1).mean(),100*np.mean([(set(np.flatnonzero((y>=4)&(y<=11)))==set(o[3:11])) for y in pl])))
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex:
        run=lambda *a:[np.array(v) if v[0] is not None else None for v in zip(*ex.map(one,[(s,)+a for s in range(SEEDS)]))]
        for nm,a in (("texts only",(0,0,1,None,0)),("tests only",(0,1,0,None,0)),("sheets only, as the battle (x1)",(1,0,0,None,0)),("tests + texts",(0,1,1,None,0)),("all three, as the battle (x1)",(1,1,1,None,0)),("all three, sheet swings at textbook size (x1.41)",(2**.5,1,1,None,0))): show("34 tests: "+nm,run(*a)[0])
        # text noise inside the sheet draws (3 texts each) makes the swings look a bit larger than they are
        k,q=RK.index("kestrel"),RK.index("skribe"); f=lambda i,r:100*(S3[i,r][:,:,:n34]@W34[r]); vb=vt=0
        for r in RS: d=f("kestrel",r)-f("skribe",r); vb+=d.mean(1).var()/16; vt+=(f("kestrel",r).var(1,ddof=1).mean()+f("skribe",r).var(1,ddof=1).mean())/3/16; print("  ",r,"lead per sheet draw",d.mean(1).round(1))
        c=(2*max(0,vb-vt)/vb)**.5; print("spread of lead over sheet draws %.2f, of which text luck %.2f -> scale %.2f"%(vb**.5,vt**.5,c)); show("34 tests: all three, textbook size, text luck taken out (x%.2f)"%c,run(c,1,1,None,0)[0])
        z=ld("round2/kestrel_attack/referee/check.pkl"); dl=defaultdict(dict)
        for key in z:
            if key[0]=="sub" and key[1] in("kestrel","skribe"): dl[key[1],key[2]].setdefault(key[4],[]).append(z[key])
        old={r:SS[r] for r in RS}; sys.stdout.flush(); X23={}
        for i in("kestrel","skribe"):
            for r in RS:
                x=[]
                for ks,ms in dl[i,r].items():
                    zz=z["zero","",r,0,ks]; w=lambda t:[("Round one",t_) for t_ in t]; cv=lambda m:{("Round one",a):b for a,b in m.items()}
                    x.append(pt(marks([cv(m) for m in ms],r,(cv(zz[0]),cv(zz[1])) ))[:,:n34].mean(0))
                x=np.array(x); X23[i,r]=x-x.mean(0)
        def with23(scale):
            out=[]
            for seed in range(SEEDS):
                g=np.random.default_rng(500+seed); w=np.zeros((N,n34))
                for c_,d in zip(COL,COL[1:]): w[:,c_:d]=g.multinomial(d-c_,np.full(d-c_,1/(d-c_)),size=N)/(d-c_)/len(KK)
                s=np.zeros((N,len(RK)))
                for r in RS:
                    dr=g.integers(len(X23["kestrel",r]),size=N)
                    for i in("kestrel","skribe"): a=RK.index(i); s[:,a]+=25*(((g.multinomial(40,np.full(40,1/40),size=N)/40)@P[i,r][:,:n34]+scale*X23[i,r][dr])*w).sum(1)
                out.append(s)
            return np.array(out)
        print("draws in the earlier attack:",{r:len(X23["kestrel",r]) for r in RS}); show("34 tests: earlier attack's 20+20+3+3 sheet draws (x1)",with23(1)); show("34 tests: earlier attack's sheet draws (x1.41)",with23(2**.5))
        for sc in (1,2**.5):
            s,R,D,O=run(sc,1,1,None,1); fl=lambda x:x.reshape(-1,x.shape[-1]); print(f"\n# ALL BOARDS, sheet swings x{sc:.2f}, {SEEDS*N} redraws"); show("lists, average place (minus = Kestrel better)",R); show("detective right %, (minus = Kestrel better)",D)
            m34=[s34(i) for i in RK]; o_={i:lists({r:MU[i,r] for r in RS},USE) for i in RK}; rk=ranks(o_,RK,LS); dt=[100*np.mean([np.mean([np.average([x[1] for x in o],weights=[x[2] for x in o]) for o in D2[i,r]["plain"]]) for r in RS]) for i in RK]
            ties("34 tests",fl(s),-1,m34); ties("lists",fl(R),1,[rk[i] for i in RK]); ties("detective",fl(D),1,dt)
            OO=O.reshape(-1,len(RK),len(LS))
            for j,l in enumerate(LS): b=[i for i,p in enumerate(RK) if AU.get(p)!=l]; w=np.array(b)[OO[:,b,j].argmax(1)]; print("list",l,"first place:",{RK[i]:round(100*float((w==i).mean()),1) for i in b if (w==i).mean()>.005})
        from lists_dedup import KEEP
        for nm,kp in KEEP.items(): R=run(2**.5,1,1,kp,1)[1].reshape(-1,len(RK)); print(nm,"Kestrel first in %.1f%%, 95%% range of its average place %.1f to %.1f"%(100*(R.argmin(1)==k).mean(),*np.percentile(R[:,k],(2.5,97.5))))
