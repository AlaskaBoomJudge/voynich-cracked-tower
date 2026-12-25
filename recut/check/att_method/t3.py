from costlib import *
# (1) seam books on the neighbour-tie ruler of claim 4
print("tie ruler: seam books beside their own text (4 seeds, project recipe)")
T=[("Voynich ZL 23",VS["ZL","23"]),("Voynich IT 23",VS["IT","23"]),("Voynich ZL 1",VS["ZL","1"]),("Voynich IT 1",VS["IT","1"]),("V4135",cat(P4)),("Paris",real("Paris")),("Brussels",real("Brussels")),("Vienna 2875",real("Vienna 2875")),("F137",real("F137")),("Egerton",latin(HID["latin"][0])),("Torrella",latin(HID["latin"][3]))]
def common(s,K=100):
    """tie counted only on neighbours that are both among the 100 commonest, per such pair; and the share of such pairs"""
    w=[x for _,x in s]; p=[a for a,_ in s]; o=[]; sh=[]
    for k in(0,1):
        c=collections.Counter(w[i] for i in range(len(w)) if (i//500)%2==k); ix={x:i for i,(x,_) in enumerate(c.most_common(K))}; m=[np.zeros((K+1,K+1)) for _ in(0,1)]
        for i in range(1,len(w)):
            if p[i]==p[i-1] and i%500: m[((i//500)%2)!=k][ix.get(w[i-1],K),ix.get(w[i],K)]+=1
        a,b=[x[:K,:K] for x in m]; p0=(a.sum(0)+.5)/(a.sum()+.5*K); o.append(max((b*np.log2((a+l*p0)/(a.sum(1,keepdims=True)+l)/p0)).sum()/b.sum() for l in(10,30,100,300,1000,3000))); sh.append(b.sum()/m[1].sum())
    return 1000*np.mean(o),100*np.mean(sh)
for n,s in T:
    s=s[:N]; a=tm(s)[0]; b=[tm(seam(s,k))[0] for k in(11,12,13,14)]; c=common(s); print(f"{n:16s} true {a:6.1f} | seam books {np.mean(b):6.1f} ({min(b):.0f} to {max(b):.0f}) = {100*np.mean(b)/a:4.0f}% | pairs of two common words: {c[1]:.0f}% of pairs, tie per such pair {c[0]:.0f}",flush=True)
for i in(1,2): s=[(k//8,w) for k,w in enumerate([w for _,x in __import__('voyrun').made(f"data__controls__selfcitation__selfcite_seed{i}.txt",N) for w in x])]; print("self-copying",i,round(tm(s)[0],1),"first two words",s[:2])
# (2) one text? within-copyist against across-copyist learning
print("Vienna 4135: test each 250 words with learning words of the same copyist (other pages) or of other copyists, equal amount")
def bits(tr,te,K=100):
    c=collections.Counter(w for x in tr for _,w in x); ix={x:i for i,(x,_) in enumerate(c.most_common(K))}
    def m(z):
        q=np.zeros((K+1,K+1))
        for x in z:
            for (a,u),(b,v) in zip(x,x[1:]):
                if a==b: q[ix.get(u,K),ix.get(v,K)]+=1
        return q
    a,b=m(tr),m(te); p0=(a.sum(0)+.5)/(a.sum()+.5*(K+1)); return (b*np.log2((a+100*p0)/(a.sum(1,keepdims=True)+100)/p0)).sum(),b.sum()
us=collections.defaultdict(list)
for n in P4: us[UID[n]].append([((n,a),w) for a,w in pg[n]])
r=random.Random(1); A=[0,0];B=[0,0]; al=[(u,x) for u,v in us.items() for x in v]
for u,v in us.items():
    for i,x in enumerate(v):
        tr=v[:i]+v[i+1:]; n=sum(map(len,tr)); 
        if n<900: continue
        b=bits(tr,[x]); A[0]+=b[0];A[1]+=b[1]
        for rep in range(5):
            o=[y for w,y in al if w!=u]; r.shuffle(o); t=[];k=0
            for y in o:
                if k<n: t.append(y); k+=len(y)
            b=bits(t,[x]); B[0]+=b[0]/5;B[1]+=b[1]/5
print("same copyist %.1f, other copyists %.1f"%(1000*A[0]/A[1],1000*B[0]/B[1]))
