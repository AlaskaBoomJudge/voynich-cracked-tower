"""where is the cut, sharp or slide, does 8 look like 7"""
from base import *; from scipy.stats import fisher_exact; from scipy.optimize import minimize; from scipy.special import log_expit,expit
rng=np.random.default_rng(2); P=read(); d=P["f116r"]; X=tab(d["L"],kt); Y=tab(d["L"],ed); n=50; ln=np.arange(1,51.)
def ll(p,Z): p=np.clip(p,1e-9,1-1e-9); return (Z[:,0]*np.log(p)+Z[:,1]*np.log(1-p)).sum()
for nm,Z in(("k/t",X),("edy/ey",Y)):
    g=Gc(Z,3); c=np.arange(3,48); base=ll(np.full(50,Z[:,0].sum()/Z.sum()),Z); print("==",nm,"best cut",c[g.argmax()],"G",round(g.max(),2))
    print("  G by cut",[(int(a),round(float(b),1)) for a,b in zip(c,g) if 14<=a<=40])
    print("  95% likelihood set (within 3.84)",c[g>g.max()-3.84].tolist()); w=np.exp((g-g.max())/2); w/=w.sum(); o=np.argsort(-w); k=(np.cumsum(w[o])<.95).sum()+1; print("  flat-prior 95% set",sorted(c[o[:k]].tolist()),"P(cut before 30) %.2f at 30 %.2f after %.2f"%(w[c<30].sum(),w[c==30].sum(),w[c>30].sum()))
    # parametric bootstrap: true step after 30, how often does the best cut fall at <=28 / <=23; how wide
    p=np.where(ln<=30,Z[:30,0].sum()/Z[:30].sum(),Z[30:,0].sum()/Z[30:].sum()); T=Z.sum(1).astype(int); B=rng.binomial(T,p,size=(5000,50)); q=Gc(np.stack([B,T-B],-1),3); b=q.argmax(1)+3; loss=q.max(1)-q[:,27]; print("  if the true cut were 30: best cut <=28 in %.2f, <=23 in %.2f; real shortfall of cut 30 is %.1f, that or more in %.2f"%((b<=28).mean(),(b<=23).mean(),g.max()-g[27],(loss>=g.max()-g[27]-1e-9).mean()))
    # slide: a+b*logistic((x-c)/w)
    def L(t,w): a,b,c=t; e=a+b*expit((ln-c)/w); return -(Z[:,0]*log_expit(e)+Z[:,1]*log_expit(-e)).sum()
    r=[]
    for w in(.05,.5,1,2,3,4,6,8,12,20): m=min((minimize(L,(a,b,c),args=(w,),method="Nelder-Mead",options=dict(maxiter=3000,xatol=1e-3,fatol=1e-4)) for a,b,c in((0,2 if nm=="k/t" else -2,28),(0,2 if nm=="k/t" else -2,24),(0,2 if nm=="k/t" else -2,32))),key=lambda r:r.fun); r.append((w,round(2*(-m.fun-base),1),round(float(m.x[2]),1)))
    print("  smooth slide (width w, G, middle):",r)
    m=minimize(lambda t:-(Z[:,0]*log_expit(t[0]+t[1]*ln)+Z[:,1]*log_expit(-t[0]-t[1]*ln)).sum(),(0,0),method="Nelder-Mead"); print("  straight line on logit G %.1f"%(2*(-m.fun-base)))
    # trend inside top 30 and inside lower 20, line shuffles
    for a,b in((0,30),(30,50),(17,30)):
        z=Z[a:b]; t=np.arange(b-a); s=lambda z:(z[...,0]*(t-t.mean())).sum(-1)-(z[...,1]*(t-t.mean())).sum(-1)*z[...,0].sum(-1)/z[...,1].sum(-1)
        q=np.array([s(z[rng.permutation(b-a)]) for _ in range(10000)]); print("  trend inside lines %d-%d: p two-sided %.3f direction %+.1f"%(a+1,b,(np.abs(q)>=abs(s(z))-1e-9).mean(),s(z)))
    # further cut within the top part
    g1=Gc(Z[:30],5); q=np.array([Gc(Z[:30][rng.permutation(30)],5).max() for _ in range(5000)]); print("  largest cut inside 1-30: after",g1.argmax()+5,"G %.1f p %.3f"%(g1.max(),(q>=g1.max()-1e-9).mean()),Z[:g1.argmax()+5].sum(0),Z[g1.argmax()+5:30].sum(0))
    # two cuts
    h=lambda z:float(xl(z).sum()-xl(z.sum()))
    C=np.vstack([[0,0],Z.cumsum(0)]); best=max(((2*(h(C[a])+h(C[b]-C[a])+h(C[50]-C[b])-h(C[50])),a,b) for a in range(3,45) for b in range(a+3,48))); print("  best two cuts G %.1f after %d and %d"%best,[ (C[j]-C[i]).astype(int).tolist() for i,j in((0,best[1]),(best[1],best[2]),(best[2],50))])
    s=[17,30,45]; print("  par 6 v 7",Z[17:30].sum(0),Z[30:45].sum(0),"G %.1f"%g2(Z[17:30].sum(0),Z[30:45].sum(0)),"par 7 v 8",Z[30:45].sum(0),Z[45:].sum(0),"Fisher p %.3f"%fisher_exact([Z[30:45].sum(0),Z[45:].sum(0)])[1],"par 1-5 v 6",Z[:17].sum(0),Z[17:30].sum(0),"p %.3f"%fisher_exact([Z[:17].sum(0),Z[17:30].sum(0)])[1])
    print("  lines 18-22",Z[17:22].sum(0),"23-30",Z[22:30].sum(0),"31-35",Z[30:35].sum(0),"36-45",Z[35:45].sum(0),"46-50",Z[45:].sum(0),"Fisher 23-30 v 31-50 p %.4f"%fisher_exact([Z[22:30].sum(0),Z[30:].sum(0)])[1])
