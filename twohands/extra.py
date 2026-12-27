"""Added after the main run: is the A/B letter difference only size and crowding? -> extra.txt"""
import sys; sys.path[:0]=["twohands"]
from run import *; from scipy.stats import spearmanr
R,N=read("half"); cw=Counter(r["word"] for r in {(r["page"],r["box"]):r for r in R}.values()); wo=[w for w,_ in cw.most_common()]; M,a,b=halves(R,N,wo[::2],wo[1::2]); a,b=unit(a,b); X=(told(a,b,ST)+told(b,a,ST))/2; Q=np.array([np.mean([N[p] for p in N if OF[p]==i],0) for i in range(NS)])
print("ranking of A/B by one page property alone (0.5 = none):",{k:round(max(auc(Q[:,i],ST),1-auc(Q[:,i],ST)),2) for i,k in enumerate(NU)})
print("inside A only (23 sheets): does the A-to-B letter score follow the property? rank r, p; and the sign B would predict")
for i,k in enumerate(NU): r=spearmanr(Q[~ST,i],X[~ST]); print(f"  {k:7s} {r[0]:+.2f} p {r[1]:.2f}   B has {'more' if Q[ST,i].mean()>Q[~ST,i].mean() else 'less'}")
S=(Q-Q.mean(0))/Q.std(0); D=np.column_stack([np.ones(NS),S[:,[0,5]]]); c=np.linalg.lstsq(D[~ST],X[~ST],rcond=None)[0]; e=X-D@c; print("size and line step slopes learned on A sheets only, then applied to all: ranking %.2f, mean gap B-A %.2f of %.2f before"%(auc(e,ST),e[ST].mean()-e[~ST].mean(),X[ST].mean()-X[~ST].mean()))
# closest matches: each B sheet with its 2 nearest A sheets in size and line step
n=[np.argsort(((S[~ST][:,[0,5]]-S[i,[0,5]])**2).sum(1))[:2] for i in np.nonzero(ST)[0]]; d=[X[i]-X[~ST][j].mean() for i,j in zip(np.nonzero(ST)[0],n)]; print("B sheet minus its 2 nearest A sheets in size and line step:",*[f"{K[i]}{v:+.1f}(A {','.join(np.array(K)[~ST][j])})" for i,j,v in zip(np.nonzero(ST)[0],n,d)],"; mean left-over mismatch in size, step (sd units):",np.round(np.mean([S[i,[0,5]]-S[~ST][j][:,[0,5]].mean(0) for i,j in zip(np.nonzero(ST)[0],n)],0),2))
print("sheets, size and line step:",*[f"{K[i]}{'(B)' if ST[i] else ''} {Q[i,0]/3:.1f}/{Q[i,5]:.0f}" for i in np.argsort(Q[:,5])])
g=np.random.default_rng(1); I=np.nonzero(~ST)[0]; J=np.nonzero(ST)[0]
for nm,cols in (("line step",[5]),("line step and size",[0,5])):
    z=[]
    for _ in range(4000):
        i,j=g.choice(I,len(I)),g.choice(J,len(J)); D=np.column_stack([np.ones(NS),S[:,cols]]); c=np.linalg.lstsq(D[i],X[i],rcond=None)[0]; e=X-D@c; z.append(e[j].mean()-e[i].mean())
    print(f"B-A letter gap left after {nm}, slope from A sheets only: median {np.median(z):+.1f}, 95% {np.quantile(z,.025):+.1f} to {np.quantile(z,.975):+.1f} (before: {X[ST].mean()-X[~ST].mean():+.1f})")
r=spearmanr(Q[~ST,5],X[~ST]); print("line step against letter score inside A: r %.2f p %.4f; without G3 Q1: "%r+"r %.2f p %.4f"%tuple(spearmanr(Q[[k for k in I if K[k] not in('G3','Q1')],5],X[[k for k in I if K[k] not in('G3','Q1')]]))+"; inside B r %.2f p %.2f"%tuple(spearmanr(Q[ST,5],X[ST])))
