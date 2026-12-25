from a5f import *
rr.seed(77);t0=time.time()
def quad(Y):
    S=np.zeros(P);C=np.zeros(P)
    for s in Y:
        n=len(s.w)
        if n<6: continue
        m=(s.M.sum()-np.trace(s.M))/(n*(n-1));Q=s.M-m
        for i in range(n-3): S[s.p]+=Q[i,i+2]*Q[i+1,i+3];C[s.p]+=1
    return S,C
B=lambda w:units(w)[0] in "CS"; Q=lambda w:w[:2]=="qo"
def pats(Y):
    """page counts: BQB, QBQ, BQBQ/QBQB, longest"""
    o=np.zeros((P,5))
    for s in Y:
        t="".join("b" if B(w) else "q" if Q(w) else "." for w in s.w)
        o[s.p,0]+=sum(t[i:i+3]=="bqb" for i in range(len(t)));o[s.p,1]+=sum(t[i:i+3]=="qbq" for i in range(len(t)));o[s.p,2]+=sum(t[i:i+4] in("bqbq","qbqb") for i in range(len(t)));o[s.p,3]+=sum(t[i:i+5] in("bqbqb","qbqbq") for i in range(len(t)));o[s.p,4]+=sum(t[i:i+2] in("bq","qb") for i in range(len(t)))
    return o
def trip(Y,sel=None):
    """share of lag2 excess by middle, pagewise (sum,count) with baseline free of the middle word"""
    S=np.zeros((P,2));C=np.zeros((P,2))
    for s in Y:
        n=len(s.w)
        if n<4: continue
        tot=(s.M.sum()-np.trace(s.M))/2;rs=s.M.sum(1)-np.diag(s.M)
        for i in range(n-2):
            k=0 if Q(s.w[i+1]) else 1;S[s.p,k]+=s.M[i,i+2]-(tot-rs[i+1])/((n-1)*(n-2)/2);C[s.p,k]+=1
    return S,C
for s in X: np.fill_diagonal(s.M,0)
oddp=np.zeros(P,bool)
for s in X: oddp[s.p]=s.odd
S,C=trip(X);print("middle word starts qo:",fm(bs(S[:,0],C[:,0])),int(C[:,0].sum())," other middle:",fm(bs(S[:,1],C[:,1])),int(C[:,1].sum())," share of whole excess carried by qo middles:",round(S[:,0].sum()/S.sum(),2))
for h in(True,False): m=oddp==h;print("   ","odd" if h else "even",fm(bs(S[m,0],C[m,0])),fm(bs(S[m,1],C[m,1])))
H0=[s for s in X if s.odd];H1=[s for s in X if not s.odd];Z0,_=design(H0);Z1,_=design(H1);a,b=fit(Z0,use,30),fit(Z1,use,30)
def draw(Y,b): return reorder(Y,Y,simpage(Y,b,1,30)[4])
R0=[];R1=[]
for k in range(25):
    zero=np.zeros(D);Y=reorder(X,X,[rr.sample(range(len(s.w)),len(s.w)) for s in X]);R0.append((quad(Y)[0],pats(Y),trip(Y)[0]))
    Y=draw(H0,b)+draw(H1,a);R1.append((quad(Y)[0],pats(Y),trip(Y)[0]))
print("   model (held-out first-order rules): qo middle",round(100*np.mean([r[2][:,0].sum() for r in R1])/C[:,0].sum(),2),"other",round(100*np.mean([r[2][:,1].sum() for r in R1])/C[:,1].sum(),2))
q,c=quad(X);r1000=lambda x:1000*x.sum()/c.sum()
print("pairs of pairs covariance x1000: real",round(r1000(q),2)," shuffled",round(np.mean([r1000(r[0]) for r in R0]),2),"+-",round(np.std([r1000(r[0]) for r in R0]),2)," first-order rules",round(np.mean([r1000(r[0]) for r in R1]),2),"+-",round(np.std([r1000(r[0]) for r in R1]),2),"| real minus rules",fm(bs(q-np.mean([r[0] for r in R1],0),c,scale=1000)))
for h in(True,False): m=oddp==h;print("   ","odd" if h else "even",fm(bs((q-np.mean([r[0] for r in R1],0))[m],c[m],scale=1000)))
p=pats(X)
for k,t in enumerate(("bench-qo-bench","qo-bench-qo","four alternating","five alternating","any bench/qo neighbours")):
    e0=np.mean([r[1][:,k] for r in R0],0);e1=np.mean([r[1][:,k] for r in R1],0);W=rng.multinomial(P,np.ones(P)/P,size=2000);x0=np.percentile(W@p[:,k]/(W@e0),[2.5,97.5]);x1=np.percentile(W@p[:,k]/(W@e1),[2.5,97.5])
    print(f"  {t:26s} real {p[:,k].sum():.0f}  shuffled {e0.sum():.0f} ratio {p[:,k].sum()/e0.sum():.2f} [{x0[0]:.2f},{x0[1]:.2f}]  rules {e1.sum():.0f} (sd {np.std([r[1][:,k].sum() for r in R1]):.0f}) ratio {p[:,k].sum()/e1.sum():.2f} [{x1[0]:.2f},{x1[1]:.2f}] | odd {p[oddp,k].sum()/e1[oddp].sum():.2f} even {p[~oddp,k].sum()/e1[~oddp].sum():.2f}")
print("sections of four-alternating:",collections.Counter({(META[n].get('I'),META[n].get('H')):0 for n in names}) and {str(k):(int(sum(p[i,2] for i,n in enumerate(names) if META[n].get('I')==k)),round(sum(np.mean([r[1][i,2] for r in R0]) for i,n in enumerate(names) if META[n].get('I')==k),1)) for k in "ABCHPST"})
# calibration of residual for quad in first-order worlds
print("calibration: quad real-minus-rules in worlds made of first-order rules",flush=True)
ba=fit(design(X)[0],use,30);v=[]
for k in range(6):
    Y=draw(X,ba);Y0=[s for s in Y if s.odd];Y1=[s for s in Y if not s.odd];za,zb=design(Y0)[0],design(Y1)[0];aa,bb=fit(za,use,30),fit(zb,use,30);e=np.mean([quad(draw(Y0,bb)+draw(Y1,aa))[0].sum() for _ in range(3)]);v.append(round(1000*(quad(Y)[0].sum()-e)/c.sum(),2));print("  ",v[-1],round(time.time()-t0),flush=True)
# self-copying: qo middles
for k in(1,2,3):
    Y=units_to(HM.native(f"data__controls__selfcitation__selfcite_seed{k}.txt"));pp={}
    for s in Y:
        n=len(s.w);s.M=np.zeros((n,n));s.p=pp.setdefault(s.page,len(pp))
        for i in range(n):
            for j in range(i): s.M[i,j]=s.M[j,i]=like(s.w[i],s.w[j])
    P=len(pp);S,C=trip(Y);print("self-copying",k,"qo middle",fm(bs(S[:,0],C[:,0])),"other",fm(bs(S[:,1],C[:,1])))
