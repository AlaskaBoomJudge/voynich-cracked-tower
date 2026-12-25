"""Topic words that share spelling; true unrenamed languages; size-matched shifts; classifier choices; base rates."""
import sys; sys.path.insert(0,"../words")
from words import *
import words
from score import report
from multiprocessing import Pool
D=voy(); SH=shapes()
def fam_topic(rng,A,B,nf,sd):
    """nf word families. A family = all words holding one random 2-4 letter chunk (taken from a real word); each family is one 'topic', all its words rise or fall together by swapping with the other words. Every other word keeps its relative rate and nobody's spelling changes."""
    V=Counter(w for s in A+B for w in s); W=[w for w,_ in V.most_common(1500)]; g={}
    for _ in range(nf):
        w=W[int(rng.integers(0,150))]
        if len(w)<3: continue
        k=int(rng.integers(2,min(4,len(w)-0)+1)); i=int(rng.integers(0,len(w)-k+1)); c=w[i:i+k]; t=rng.normal(0,sd)
        for v in W:
            if c in v and v not in g: g[v]=t
    return g
def resamp(rng,B,g):
    o=[]
    for s in B:
        p=np.array([np.exp(g.get(w,0)) for w in s]); p/=p.sum(); o.append([s[i] for i in rng.choice(len(s),len(s),p=p)])
    return o
def job(a):
    kind,row,seed=a; rng=np.random.default_rng(seed)
    if kind.startswith("fam") or kind.startswith("tilt"):
        A,B=[[x for x in D[g].values() if len(x)>=20] for g in ROWS[row]]; al=A+B; sw=len(A)>len(B); n=min(len(A),len(B)); s=set(rng.permutation(len(al))[:n]); u=[al[i] for i in s]; v=[al[i] for i in range(len(al)) if i not in s]; x,z=(v,u) if sw else (u,v)
        if kind.startswith("fam"): g=fam_topic(rng,x,z,int(kind[3:]),rng.uniform(.8,2.5)); z=resamp(rng,z,g); cov=sum(w in g for s in x for w in s)/sum(map(len,x))
        else: z=tilt(rng,[q*3 for q in z],rng.uniform(.5,2.5)); cov=1
        return kind,row,feats(x,z),cov
    # real books with true spellings: no renaming, no twins, subject only
    lib=LIB; b=rng.choice([q for q in lib if not q.startswith(FAKE)]); S=lib[b]; keys=[k for k in S if len(S[k])>=1500]; ka,kb=rng.choice(keys,2,replace=False)
    def run(k,n):
        x=S[k]; st=rng.integers(0,len(x)); x=x[st:]+x[:st]; o=[];i=0
        for q in n: o.append([x[(i+j)%len(x)] for j in range(q)]); i+=q
        return o
    na,nb=SH[row]; return "real",row,feats(run(ka,na),run(kb,nb)),str(b)
def ini(): words.LIB=library(); globals()["LIB"]=words.LIB
if __name__=="__main__":
    J=[(k,r,1000*i+j+7*len(k)) for r in ROWS for j,k in enumerate(("real","fam3","fam6","fam12","tilt")) for i in range(500)]
    with Pool(8,ini) as p: R=p.map(job,J,chunksize=20)
    for r in ROWS:
        F,y,bk=loadp(r); C=Clf(F,y); A,B=[[x for x in D[g].values() if len(x)>=20] for g in ROWS[r]]; ob=feats(A,B); print("\n##",r,"Voynich ALL",round(ob[8],2),"spelling",round(ob[3],2))
        for k in("real","fam3","fam6","fam12","tilt"):
            q=[x for x in R if x[0]==k and x[1]==r]; G=np.array([x[2] for x in q]); p=C.p(G); s=p[:,2]+p[:,3]; t=p[:,1]+p[:,3]; m=(G[:,8]>=ob[8]/2)&(G[:,8]<=ob[8]*2)
            cv="" if k in("real","tilt") else f" share of running words in the topic families {np.median([x[3] for x,mm in zip(q,m) if mm]):.2f};"
            print(f" {k:6s} size-matched n {m.sum()};{cv} movement {np.median(G[m][:,8]):.2f}; spelling mid {np.median(G[m][:,3]):.2f} 95% {np.quantile(G[m][:,3],.95):.2f} share>=Voynich {np.mean(G[m][:,3]>=ob[3]):.3f}; 'shift'>=.8 {np.mean(s[m]>=.8):.2f}; 'subject'>=.8 {np.mean(t[m]>=.8):.2f}")
        F0,y0,b0,P,kk=report(r,ob[8]/2,ob[8]*2,quiet=True); vb=np.array([x.startswith(FAKE) for x in b0]); S=P[:,2]+P[:,3]; T=(y0>=2); U=(y0==1)|(y0==3)
        print(" base rates among size-matched practice: shift true",round(T[kk].mean(),2),"(Voynich-like",round(T[kk&vb].mean(),2),") subject true",round(U[kk].mean(),2))
        for nm,mm in(("all",kk),("Voynich-like",kk&vb)): print(f"  {nm}: 'shift' yes>=.8 when truth SUBJECT only {np.mean(S[mm&(y0==1)]>=.8):.2f} (n {(mm&(y0==1)).sum()}), when shift true {np.mean(S[mm&T]>=.8):.2f}")
        print(" classifier choices, shift/subject:")
        for l2 in(.3,30,300): q=Clf(F,y,l2).p(ob[None])[0]; print("   l2",l2,round(q[2]+q[3],2),round(q[1]+q[3],2))
        for i in range(8): X=F.copy(); X[:,i]=0; o=ob.copy(); o[i]=0; q=Clf(X,y).p(o[None])[0]; print("   without",FN[i],round(q[2]+q[3],2),round(q[1]+q[3],2))
        k=(F[:,8]>=ob[8]/2)&(F[:,8]<=ob[8]*2); q=Clf(F[k],y[k]).p(ob[None])[0]; print("   trained on similar size only",round(q[2]+q[3],2),round(q[1]+q[3],2))
        rg=np.random.default_rng(2); Q=[]
        for _ in range(20): i=rg.integers(0,len(y),len(y)); q=Clf(F[i],y[i]).p(ob[None])[0]; Q.append((q[2]+q[3],q[1]+q[3]))
        print("   refits on resampled practice, 10-90%:",np.quantile(Q,[.1,.9],axis=0).round(2).tolist())
