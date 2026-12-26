from lib import *
import sys
def ab(w): # Latin short marks, as a scribe would: endings cut to a mark, m and n to a bar
    w=re.sub("(orum|arum|erum)$","4",w); w=re.sub("us$","9",w); w=re.sub("ur$","2",w); w=re.sub("(is|es|it|et)$","3",w); return re.sub("[aeiou][mn]$","~",w)
hard=lambda w:(lambda m:m[1] if m and m[1] else w)(re.match(r"(.*[^aeiou])[aeiou]+[^aeiou]*$",w)) # ending left off
bar=lambda w:(lambda m:m[1]+"~" if m and m[1] else w)(re.match(r"(.*[^aeiou])[aeiou]+[^aeiou]*$",w)) # any ending = one and the same mark
def lines(f):
    def g(T,r): return [(n,[y for l in L for y in [f(l,r)] if y]) for n,L in T]
    return g
ew=lambda f:lines(lambda l,r:[f(w) for w in l])
def sp(p):
    def f(l,r):
        o=[];
        for w in l:
            if o and r.random()<p/2: o[-1]+=w
            else: o.append(w)
        q=[]
        for w in o:
            if len(w)>3 and r.random()<p/2: k=r.randrange(1,len(w)); q+=[w[:k],w[k:]]
            else: q.append(w)
        return q
    return lines(f)
def homo(k): # k spellings of every ending: last two signs replaced by one of k sets of signs
    A="".join(map(chr,range(0x4e00,0x9000)));d={}
    def s(w,r):
        i=r.randrange(k); return w[:-2]+"".join(d.setdefault((c,i,j),A[len(d)]) for j,c in enumerate(w[-2:]))
    return lines(lambda l,r:[s(w,r) for w in l])
def filler(p,own):
    def g(T,r):
        W=[w for _,L in T for l in L for w in l]; i=iter(W); al=[w for w in W]; nul=[al[r.randrange(len(al))] for _ in range(60)]
        return [(n,[[ (r.choice(al) if own else r.choice(nul)) if r.random()<p else next(i) for _ in l] for l in L]) for n,L in T]
    return g
def free(l,r): l=l[:]; r.shuffle(l); return l
def swapn(l,r):
    l=l[:]
    for i in range(len(l)-1):
        if r.random()<.5: l[i],l[i+1]=l[i+1],l[i]
    return l
def book(kind):
    def g(T,r):
        C=[w for w,_ in Counter(w for _,L in T for l in L for w in l).most_common()]; v=[w for w,_ in Counter(w for _,L in V for l in L for w in l).most_common()]; v+=[x+y for x in v[:300] for y in v[:60]]; v=list(dict.fromkeys(v))
        if kind=="any": h=v[:len(C)]; r.shuffle(h)
        else: h=v[:len(C)]
        m=dict(zip(C,h)); return [(n,[[m[w] for w in l] for l in L]) for n,L in T]
    return g
def copy(p):
    def g(T,r):
        al=[c for _,L in T for l in L for w in l for c in w]; o=[]
        for n,L in T:
            q=[]
            for l in L:
                z=[]
                for w in l:
                    src=(q[-1]+z) if q else z
                    if src and r.random()<p:
                        w=list(r.choice(src)); k=r.randrange(len(w)); w[k]=r.choice(al); w="".join(w)
                    z.append(w)
                q.append(z)
            o.append((n,q))
        return o
    return g
def two(T,r):
    al=sorted({c for _,L in T for l in L for w in l for c in w}); x=[a+b for a in "abcdefghijklmn" for b in "abcdefghijklmn"]; m=dict(zip(al,r.sample(x,len(al)))); return [(n,[["".join(m[c] for c in w) for w in l] for l in L]) for n,L in T]
srt=ew(lambda w:"".join(sorted(w)))
def mix(*F):
    def g(T,r):
        for f in F: T=f(T,r)
        return T
    return g
TR=[("as is",lambda T,r:T),("endings short marks",ew(ab)),("every ending = one same bar",ew(bar)),("endings left off",ew(hard)),("wrong spaces 10%",sp(.1)),("wrong spaces 20%",sp(.2)),("wrong spaces 30%",sp(.3)),("2 spellings per ending",homo(2)),("3 spellings per ending",homo(3)),("half filler, 60 filler words",filler(.5,False)),("half filler, own words",filler(.5,True)),("neighbors swapped half the time",lines(swapn)),("word order free in line",lines(free)),("word code, any order",book("any")),("word code, by commonness",book("rank")),("copying 30%",copy(.3)),("copying 60%",copy(.6)),("copying 80%",copy(.8)),("letters sorted in word",srt),("letter = pair of signs",two),
("marks+10% spaces",mix(ew(ab),sp(.1))),("marks+10% spaces+2 spellings",mix(ew(ab),sp(.1),homo(2))),("marks+20% spaces+30% copying",mix(ew(ab),sp(.2),copy(.3))),("free order+10% spaces",mix(lines(free),sp(.1))),("half filler+marks+10% spaces",mix(filler(.5,True),ew(ab),sp(.1)))]
if __name__=="__main__":
    n=sys.argv[1]; T=load(n); print(n,"| same | different, normal | strict | both words 4+ signs",flush=True)
    for lab,f in TR:
        U=f(T,random.Random(7)); s=score(U); q=score(U,ctrl="start2"); k=score(U,keep=lambda x:min(len(x["a"]),len(x["b"]))>3); print(f"{lab:32s} {show(s)} | {show(q)} | {show(k)}",flush=True)
