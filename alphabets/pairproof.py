"""Can the bill tell 'one letter, two forms' from 'two letters'? Disguised languages; two forms chosen by neighbour, at random, or by page."""
from proof import *
import itertools
def job2(a):
    n,kind,seed=a; W=texts()(n)[:9000]; r=random.Random(seed); c=[x for x,_ in collections.Counter("".join(W)).most_common(15)]; X=r.choice(c[:12]); Y="#"; trig=set(r.sample(c,6)); out=[]
    for j,w in enumerate(W):
        t=[]
        for i,x in enumerate(w):
            if x==X:
                q={"neighbour":.85 if i and w[i-1] in trig else .1,"random":.35,"page":.6 if (j//250)%3 else .1,"place":.9 if i==0 else .1}[kind]
                if r.random()<q: x=Y
            t.append((x,x))
        out.append(tuple(t))
    def d(x,y): return bill(out,lambda t:[((x if u==y else u),f) for u,f in t],3)[0]-b0
    b0=bill(out,list,3)[0]; oth=[d(x,y) for x,y in r.sample([p for p in itertools.combinations(c,2)],30)]; v=d(X,Y); return n,kind,X,round(v,3),sum(o>v for o in oth)/30,round(min(oth),3),sum(o<0 for o in oth)
if __name__=="__main__":
    with Pool(10) as p: R=p.map(job2,[(n,k,s) for k in("neighbour","random","page","place") for n in("Pliny","Italian","German","Caesar") for s in(1,2,3)],chunksize=1)
    for k in("neighbour","random","page","place"):
        S=[r for r in R if r[1]==k]; print(k,": merging the two forms makes it cheaper in",sum(r[3]<0 for r in S),"of",len(S),"; merging two real letters in",sum(r[6] for r in S),"of",30*len(S)); print("   ",[(r[0][:2],r[2],r[3],"others from",r[5]) for r in S])
