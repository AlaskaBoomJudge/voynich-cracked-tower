import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from width import *
z=Score(Q,FN);E=z.E["raw"];one=np.array([len(p[8])==1 or len(p[9])==1 for p in Q])
i=np.flatnonzero((K=="g")&~np.isnan(d)&~np.isnan(E));n=d[i]<.5
print("one-sign words among narrow",one[i][n].sum(),"of",n.sum(),"wide",one[i][~n].sum(),"of",(~n).sum()); m=~one[i]; print("without them: narrow %.3f (%d) wide %.3f (%d)"%(E[i][n&m].mean(),(n&m).sum(),E[i][~n&m].mean(),(~n&m).sum()))
r=np.random.default_rng(1);j=i[m];nn=n[m];ex=E[j][nn].mean()-E[j][~nn].mean();c=0
for _ in range(4000):
    o=np.argsort(S[j]+r.random(len(j))*.9);o2=np.argsort(S[j],kind="stable");k=nn.copy();k[o2]=nn[o];c+=E[j][k].mean()-E[j][~k].mean()>=ex
print("  shuffle within sheet",c/4000)
P1=[p for p in Q if len(p[8])>1 and len(p[9])>1]
for mt in(True,False): a=Score(P1,FN,mt); print("no one-sign words, share raw/off, matched",mt,a.calc("raw")[3].round(2),a.calc("off")[3].round(2))
out=np.array(out);print("splits off:",np.sort(out[:,0]).round(2),"raw:",np.sort(out[:,1]).round(2)," main>=.5:",(out.max(1)>=.5).sum(),"of 20")
import odds
for src in("ZL","IT"):
    P=[p for p in odds.pr(odds.rows(src,"1")) if len(p[4])>1 and len(p[5])>1]
    for mode in("raw","off"): x,Z=odds.fit(P,mode,1000);print(src,mode,"own score, no one-sign words: share %.2f (%s)"%(x[1]/x[0],np.percentile(Z[:,1]/Z[:,0],[2.5,97.5]).round(2)))
    x=odds.fit([p for p in odds.pr(odds.rows(src,"1")) if not p[6]],"raw");print("   no top lines raw",round(x[1]/x[0],2))
