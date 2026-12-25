from base import *
def pieces(s,L=8): return [(a,x[i:i+L]) for a,x in s for i in range(0,len(x),L)]
def spell(s,k,seed=11):
    r=random.Random(seed); return [(a,[f"{w}~{r.randrange(k)}" for w in x]) for a,x in s]
def spellm(s,main=.7,seed=11):
    r=random.Random(seed); return [(a,[f"{w}~{0 if r.random()<main else r.choice((1,2))}" for w in x]) for a,x in s]
def sj(s,p,seed=12):
    r=random.Random(seed); o=[]
    for a,x in s:
        y=[]; i=0
        while i<len(x):
            w=x[i]
            if i+1<len(x) and r.random()<p: w+=x[i+1]; i+=1; y.append(w)
            elif len(w)>1 and r.random()<p: c=r.randrange(1,len(w)); y+=[w[:c],w[c:]]
            else: y.append(w)
            i+=1
        o.append((a,y))
    return o
def blur(s,q,seed=13):
    r=random.Random(seed); o=[]
    for a,x in pieces(s):
        if r.random()<q: x=list(x); r.shuffle(x)
        o.append((a,x))
    # glue pieces of a section together again
    g=[]
    for a,x in o:
        if g and g[-1][0]==a: g[-1][1].extend(x)
        else: g.append((a,list(x)))
    return g
def flat(s,n): return [w for _,x in s for w in x][:n]
def mixbook(a,b,n,ch=750):
    A,B=flat(a,n//2),flat(b,n//2); o=[]
    for i in range(0,n//2,ch): o+=[(f"a{i}",A[i:i+ch]),(f"b{i}",B[i:i+ch])]
    return o
N=21700
CH=lambda n=N:cut(book(HID["castilian"][0]),n); EG=lambda n=N:cut(book(HID["latin"][0]),n); SP=lambda n=N:gospel("Spanish",n); EN=lambda n=N:gospel("English",n)
