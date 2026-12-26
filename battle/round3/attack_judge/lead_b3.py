"""(b) the honest figure for the 34 tests: fresh sheet swings (sheets_b2.pkl), text luck taken out, textbook size; 12 seeds x 5,000"""
from ajlib import *; O=pickle.load(open(H/"sheets_b2.pkl","rb")); n=len(A34); COL=np.cumsum([0]+[len(T34[k]) for k in KK]); N,SEEDS=5000,12
D={};V=0;V1=0
for r in RS:
    ks=sorted({k[3] for k in O if k[1]==r}); q=[]; tv=[]
    for k in ks:
        z=(O["0",r,0,k],O["0",r,1,k]); m={i:pt(marks([v for a,v in O.items() if a[0]==i and a[1]==r and a[3]==k],r,z))[:,:n] for i in("kestrel","skribe")}; q.append(m["kestrel"].mean(0)-m["skribe"].mean(0)); tv.append(sum((100*(x@W34[r])).var(ddof=1)/len(x) for x in m.values()))
    q=np.array(q); L=100*q@W34[r]; K=len(ks); t=np.mean(tv); e=(L.var(ddof=1) if r[0]=="A" else L.var()); c=2*max(0,e-t*(1 if r[0]=="A" else (K-1)/K)); D[r]=(q-q.mean(0))*(c/L.var())**.5; V+=c/16; V1+=L.var()/16
    print(r,K,"draws: lead %.1f, spread between draws %.2f, text luck %.2f -> honest sheet spread %.2f"%(L.mean(),L.std(),t**.5,c**.5))
print("sheet spread of the average lead: as drawn %.2f, textbook size %.2f"%(V1**.5,V**.5))
def run(mult,seed):
    g=np.random.default_rng(seed); w=np.concatenate([g.multinomial(d-c,np.full(d-c,1/(d-c)),size=N)/(d-c)/len(KK) for c,d in zip(COL,COL[1:])],1); o=np.zeros(N)
    for r in RS:
        for i,s in(("kestrel",1),("skribe",-1)): o+=s*25*(((g.multinomial(40,np.full(40,1/40),size=N)/40)@P[i,r][:,:n])*w).sum(1)
        o+=mult*25*(D[r][g.integers(len(D[r]),size=N)]*w).sum(1)
    return o
for nm,m in(("textbook size",1),("battle's size",2**-.5)):
    x=np.array([run(m,s) for s in range(SEEDS)]); f=100*(x>0).mean(1); print(f"{nm}: lead {x.mean():+.2f} [{np.percentile(x,2.5):+.1f} to {np.percentile(x,97.5):+.1f}] ahead {f.mean():.1f}%, seeds {f.min():.1f} to {f.max():.1f}")
# bell-curve version: tests, texts, sheets added up
def m34(i): return np.mean([MU[i,r][:n] for r in RS],0)
d=m34("kestrel")-m34("skribe"); vt=sum((100/len(KK))**2*d[a:b].var(ddof=1)/(b-a) for a,b in zip(COL,COL[1:]) if b-a>1); print("tests alone: spread %.2f; with the small-number correction %.2f"%((sum((100/len(KK))**2*d[a:b].var()/(b-a) for a,b in zip(COL,COL[1:])))**.5,vt**.5))
from scipy.stats import norm; print("bell curve, corrected tests + corrected sheets: ahead %.1f%%"%(100*norm.cdf(100*d@W34["A1"]/(vt+V)**.5)))
print("by kind of test, Kestrel minus skribe:",{k:round(float(100*d[a:b].mean()),1) for k,a,b in zip(KK,COL,COL[1:])},"by match",[round(float(100*(MU["kestrel",r][:n]-MU["skribe",r][:n])@W34[r]),1) for r in RS]); j=np.argsort(d*W34["A1"]); print("tests that carry the lead:",[(A34[a][1],round(float(100*d[a]*W34["A1"][a]),2)) for a in j[::-1][:6]],"against:",[(A34[a][1],round(float(100*d[a]*W34["A1"][a]),2)) for a in j[:5]])
