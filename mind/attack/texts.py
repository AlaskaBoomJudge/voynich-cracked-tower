"""Practice texts with a known answer, written in the Voynich's own pages and lines. Truth lists saved beside them."""
import json,numpy as np
def go(src,out,fn,seed):
    j=json.load(open(f"tinyai/{src}.json")); r=np.random.default_rng(seed); T={}
    for n,L in j["PG"]: T[n]=fn(L,r)
    json.dump(j,open(f"mind/attack/{out}.json","w")); json.dump(T,open(f"mind/attack/{out}_truth.json","w")); print(out,sum(map(sum,T.values())),"planted of",sum(map(len,T.values())))
def slots(L): return [(i,k) for i,(l,_,_) in enumerate(L) for k in range(len(l))]
def heavy(L,r):   # passages of 10 to 30 words said again 10 to 40 words later, about half the text
    s=slots(L); w=[L[i][0][k] for i,k in s]; t=[0]*len(w); a=12
    while a<len(w):
        n=int(r.integers(10,31)); g=int(r.integers(10,41))
        if r.random()<.5 and a>=g:
            for q in range(a,min(len(w),a+min(n,g))): w[q]=w[q-g]; t[q]=1
        a+=n
    for (i,k),x in zip(s,w): L[i][0][k]=x
    return t
def light(L,r):   # one word in four is copied whole from one of the three lines above
    t=[]
    for i,(l,_,_) in enumerate(L):
        for k in range(len(l)):
            c=int(i>0 and r.random()<.25)
            if c: u=L[i-int(r.integers(1,min(3,i)+1))][0]; c=int(len(u)>0); l[k]=u[r.integers(len(u))] if c else l[k]
            t.append(c)
    return t
def top(L,r):     # Latin with a habit: in first lines of paragraphs half of all t are written k
    t=[]
    for l,a,_ in L:
        for k in range(len(l)):
            x="".join("k" if a and c=="t" and r.random()<.5 else c for c in l[k]); t.append(int(x!=l[k])); l[k]=x
    return t
go("zl","heavy",heavy,1); go("zl","light",light,2); go("latin","latintop",top,3)
