"""Does the run of t survive dull causes? Pairs of neighboring lines inside one paragraph."""
import sys; sys.path.insert(0,"mind/attack"); from text2 import *
O=paras("zl")
def pairtest(O,drop,num="t",R=2000):
    """drop: words counted only if they pass; shared words of the two lines are left out when drop='shared'"""
    def sc(P):
        s=n=0
        for c in P:
            for a,b in zip(c[:-1],c[1:]):
                q=set(map("".join,a[0]))&set(map("".join,b[0])) if drop=="shared" else ()
                f=lambda l:sum(len(re.findall(num,w)) for w in l[0] if w not in q)-l[1]*sum(w not in q for w in l[0]); s+=f(a)*f(b); n+=1
        return s/n
    P=[]
    for *_,c in O:
        m=sum(len(re.findall(num,w)) for l in c for w in l)/max(1,sum(map(len,c))); P.append([(l,m) for l in c])
    o=sc(P); N=np.array([sc([[c[i] for i in r.permutation(len(c))] for c in P]) for _ in range(R)]); return o-N.mean(),(o-N.mean())/N.std(),((N>=o).sum()+1)/(R+1)
print("all words",pairtest(O,"")); print("words found in both lines left out",pairtest(O,"shared"))
first=[(a,b,c,[[w for w in l[1:]] for l in p]) for a,b,c,p in O]; print("first words of lines left out",pairtest([(a,b,c,[l for l in p if l]) for a,b,c,p in first],""))
for nm,z in (("ot","ot"),("other t","(?<!o)t"),("ok","ok"),("other k","(?<!o)k")): print(nm,pairtest(O,"",z))
# size in plain words: after a line rich in t / poor in t (against its paragraph), share of words with t
hi=[0,0];lo=[0,0]
for *_,c in O:
    if len(c)<4: continue
    for i in range(len(c)-1):
        for j in (i+1,):
            rest=[l for k,l in enumerate(c) if k not in(i,j)]; m=np.mean(["t" in w for l in rest for w in l]) if rest else 0; x=np.mean(["t" in w for w in c[i]]); q=hi if x>m else lo; q[0]+=sum("t" in w for w in c[j]); q[1]+=len(c[j])
print("words with t after a t-rich line %.3f, after a t-poor line %.3f"%(hi[0]/hi[1],lo[0]/lo[1]))
# the same difference when lines are shuffled inside their paragraph; also a second reading (IT2a) is not used here
def rich(O):
    hi=[0,0];lo=[0,0]
    for c in O:
        if len(c)<4: continue
        h=[(sum("t" in w for w in l),len(l)) for l in c]; H=sum(a for a,_ in h);S=sum(b for _,b in h)
        for i in range(len(c)-1):
            m=(H-h[i][0]-h[i+1][0])/max(1,S-h[i][1]-h[i+1][1]); q=hi if h[i][0]/max(1,h[i][1])>m else lo; q[0]+=h[i+1][0]; q[1]+=h[i+1][1]
    return hi[0]/hi[1],lo[0]/lo[1]
C=[c for *_,c in O]; N=np.array([rich([[c[i] for i in r.permutation(len(c))] for c in C]) for _ in range(500)]); print("t-rich / t-poor before: %.3f / %.3f; shuffled inside paragraphs %.3f / %.3f"%(*rich(C),*N.mean(0)), "p",((N[:,0]-N[:,1]>=np.subtract(*rich(C))).sum()+1)/501)
