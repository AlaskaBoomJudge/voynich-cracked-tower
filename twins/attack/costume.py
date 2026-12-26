"""p (and f, not used before) on paragraph top lines, first word left out, against every sign on other lines. Own measure: how well does the rest of the word tell them apart? 50 = not at all, 100 = always.
Rewritings of what follows the sign: none, or e/ee/ch/sh/che... -> one sign."""
from own import *
from lib import text
from scipy.stats import rankdata
def coll(T,signs,topw):
    o=[]
    for p in T:
        for ws,top,end in p[5]:
            if bool(top)!=topw: continue
            for i,w in enumerate(ws):
                if topw and i==0: continue
                for j,c in enumerate(w):
                    if c in signs: o.append((w[:j],w[j+1:],p[1]))
    return o
def rw(s,how): return re.sub(r"^(?:e+|[CS]e*)","C",s) if how else s
def auc(A,B,how,r,cap=1500):
    A=[A[i] for i in r.permutation(len(A))[:cap]];B=[B[i] for i in r.permutation(len(B))[:cap]]; X=[(a,rw(b,how),s) for a,b,s in A+B]; y=np.r_[np.ones(len(A)),np.zeros(len(B))]; S=sorted({x[2] for x in X}); f=dict(zip(S,r.permutation(len(S))%6)); F=np.array([f[x[2]] for x in X]); sc=np.zeros(len(X))
    keys=lambda x:("L"+x[0],"R"+x[1],"l"+x[0][-1:],"r"+x[1][:1],"r2"+x[1][:2],"W"+x[0]+"_"+x[1])
    for k in range(6):
        N=[Counter(),Counter()]
        for i in np.flatnonzero(F!=k): N[int(y[i])].update(keys(X[i]))
        n1=(y[F!=k]==1).sum();n0=(y[F!=k]==0).sum()
        for i in np.flatnonzero(F==k): sc[i]=sum(np.log((N[1][q]+1)/(n1+2))-np.log((N[0][q]+1)/(n0+2)) for q in keys(X[i]))
    v=[]
    for k in range(6):
        t=F==k
        if y[t].sum()>4 and (1-y[t]).sum()>4: q=rankdata(sc[t]); a=y[t].sum(); b=(1-y[t]).sum(); v.append(((q[y[t]==1].sum()-a*(a+1)/2)/a/b,a*b))
    return 100*np.average([x[0] for x in v],weights=[x[1] for x in v]),len(A)
if __name__=="__main__":
    V="oeyadlrsqCSktTKm"
    for t in("ZL","IT"):
        T=text(t)
        for sub,TT in(("all",T),("scribe 1",[p for p in T if p[2]=="1"]),("scribe 2",[p for p in T if p[2]=="2"]),("scribe 3",[p for p in T if p[2]=="3"])):
            if t=="IT" and sub!="all": continue
            for A in("p","f"):
                a=coll(TT,A,True)
                if len(a)<60: print(t,sub,A,"too few",len(a)); continue
                for how in(0,1):
                    r=np.random.default_rng(0); q=[(auc(a,coll(TT,B,False),how,r)[0],B) for B in V]; q=sorted(x for x in q if x[0]==x[0])
                    print(t,sub,A,"on top, n",len(a),"rewritten" if how else "as is   "," ".join(f"{b}:{v:.0f}" for v,b in q[:7]),"| yard t top/t",round(auc(coll(TT,"t",True),coll(TT,"t",False),how,r)[0]),"t top/k",round(auc(coll(TT,"t",True),coll(TT,"k",False),how,r)[0]),"k top/k",round(auc(coll(TT,"k",True),coll(TT,"k",False),how,r)[0]),flush=True)
        # is the e that fails to follow p made up by more ch? shares of the next sign
        for nmx,c,tp in(("p top","p",True),("f top","f",True),("t top","t",True),("k top","k",True),("t low","t",False),("k low","k",False),("p low","p",False)):
            a=coll(T,c,tp); C=Counter((b[:1] or "$") for _,b,_ in a); n=len(a); print("  ",t,nmx,n,{k:round(100*C[k]/n) for k in"eCSaody$"})
