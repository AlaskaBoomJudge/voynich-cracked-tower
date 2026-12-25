from lib import *
B=lambda w:units(w)[0] in "CS"; Q=lambda w:w[:2]=="qo"
def run(t,X):
    pg={};R=collections.defaultdict(list);tp=collections.Counter();ex=collections.Counter()
    for s in X:
        n=len(s.w);p=pg.setdefault(s.page,len(pg))
        if n<4: continue
        M=np.zeros((n,n));ty=["b" if B(w) else "q" if Q(w) else "o" for w in s.w]
        for i in range(n):
            for j in range(i): M[i,j]=M[j,i]=like(s.w[i],s.w[j])
        tot=M.sum()/2;rs=M.sum(1);np_=(n-1)*(n-2)/2
        for i in range(n-2):
            q=ty[i+1]=="q";R["qo" if q else "other"].append((p,M[i,i+2]-(tot-rs[i+1])/np_))
            if q:
                tp["".join(sorted(ty[i]+ty[i+2]))]+=1;rest=[ty[k] for k in range(n) if k!=i+1]
                for a in range(n-1):
                    for b in range(a): ex["".join(sorted(rest[a]+rest[b]))]+=1/np_
    P=len(pg);o=[]
    for k in("qo","other"):
        a=np.array(R[k]);q=a[:,0].astype(int);o.append(k+" "+fm(bs(np.bincount(q,a[:,1],P),np.bincount(q,minlength=P)))+f" n {len(a)}")
    print(f"{t:8s} middle: "+"  ".join(o)+" | pairs around qo, found/expected: "+" ".join(f"{k} {tp[k]}/{ex[k]:.0f}={tp[k]/ex[k]:.2f}" for k in sorted(tp)))
for nm in("ZL","IT","RF"): run(nm,voy(nm))
run("ZL join",voy(join=True))
X=voy()
for d in "AB": run("dial "+d,[s for s in X if META[s.page].get("L")==d])
for h in "123": run("scribe "+h,[s for s in X if META[s.page].get("H")==h])
