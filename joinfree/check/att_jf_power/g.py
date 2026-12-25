from core import *
from multiprocessing import Pool
def allin(L,k):
    """own joins of 3+2 signs per 5,000-word stretch, words from the same 250 words, half-remembering"""
    r=random.Random(k); w=fl(L); O=[]; t=0; st=0; H=[]; i=0
    while i<len(L):
        j=i;n=0
        while j<len(L) and n<5000: n+=len(L[j]); j+=1
        X=L[i:j]; q=collections.defaultdict(collections.Counter); a=collections.Counter(); b=collections.Counter()
        for x in X:
            for u,v in zip(x,x[1:]): q[u[-3:]][v[:2]]+=1; q[u[-2:]][v[:2]]+=1; b[v[:2]]+=1
        for x in X:
            if r.random()<.5: H=[]
            o=[]; lo=max(0,min(len(w)-250,t-125)); pool=w[lo:lo+250]
            for m in range(len(x)):
                if m==0: z=r.choice([x[0],r.choice(pool)]) if 0 else x[0] if r.random()<.0 else r.choice([y[0] for y in X[max(0,X.index(x)-12):X.index(x)+13]])
                else:
                    c=q.get(o[-1][-3:]) or q.get(o[-1][-2:]) or b; s=sum(c.values()); d=q.get(o[-1][-2:]) or b; sd=sum(d.values())
                    f=fe(H[-1-min(len(H)-1,int(r.expovariate(.9)))]) if H else None; p0={}
                    for y in pool: p0[y[:2]]=p0.get(y[:2],0)+1
                    u=[(c[y[:2]]/s*.6+d[y[:2]]/sd*.4)/p0[y[:2]]*(math.exp(.33*sum(e==g for e,g in zip(fe(y),f))) if f else 1) for y in pool]
                    z=r.choices(pool,u)[0] if sum(u)>0 else r.choice(pool)
                o.append(z); H=(H+[z])[-20:]; t+=1
            O.append(o)
        i=j
    return O
SET={"1-1 span all":dict(e=(1,1),span=99999),"1-1 span 8000":dict(e=(1,1),span=8000),"1-2 span all":dict(e=(1,2),span=99999),"2-1 span all":dict(e=(2,1),span=99999)}
def job(a):
    n,s,e=a; L=V if e=="ZL" else IT
    if n: L=allin(L,n)
    r=run(L,ks=(1,2,4,8),perms=40,**SET[s]); return a,r["z"],carry(L,4),looks(L)
def axes(L):
    H=jf.halves(L,500,99999); c=collections.Counter(fl(L)); VV=[w for w,n in c.most_common(300) if n>=8]; ix={w:i for i,w in enumerate(VV)}; D=0;E=0
    for h in H: x=jf.Half(gpairs(h,e=(1,1)),ix,len(VV)); D=D+x.D(); E=E+x.E
    M=D/np.sqrt(E[:-1,:-1]/2+.25); U,s,Vt=np.linalg.svd(M)
    for i in range(2):
        for nm,v in(("first word",U[:,i]),("next word",Vt[i])): o=np.argsort(v*np.sqrt([c[w] for w in VV])); print(i+1,nm," ".join(VV[j] for j in o[:12])," <> "," ".join(VV[j] for j in o[::-1][:12]))
if __name__=="__main__":
    J=[(0,s,e) for s in SET for e in("ZL","IT")]+[(k,s,e) for s in("1-1 span all","1-1 span 8000") for e in("ZL","IT") for k in range(1,7)]
    axes(V)
    with Pool(5) as p:
        for a,z,c,l in p.imap(job,J): print(a,"rep %.1f k1 %.1f k2 %.1f k4 %.1f k8 %.1f"%tuple(z),"carry",c.round(1),"kinds",l[0],"page %.0f"%l[1],flush=True)
