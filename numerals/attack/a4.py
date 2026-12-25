"""Attack 4: (a) repeat of Voynich facts and one code from the study; (b) hash clashes; (c) repeated word pairs in the clerk-like codes; (d) page-by-page book code with re-used numbers; (e) long-distance drift against two self-copying texts"""
import sys; sys.path[:0]=["numerals","pixels","numerals/attack"]
from a2 import *; from make import join
def pointer(la,sizes,p,near,rng):
    N=sum(sizes); B=book(KEY[la][1]); M,_=fit_message(book(KEY[la][0])[2000:][:N],B); pos=defaultdict(list); [pos[w].append(i) for i,w in enumerate(B)]; pg=np.repeat(np.arange(len(sizes)),sizes); used=defaultdict(list); o=[]
    for i,w in enumerate(M):
        l=pos[w]
        if used[w] and rng.random()<p: x=used[w][rng.integers(len(used[w]))]
        elif rng.random()<near: q=(pg[i]+.5)/len(sizes)*len(B); x=min(l,key=lambda x:abs(x-q))+1
        else: x=l[rng.integers(len(l))]+1
        used[w].append(x); o.append(x)
    return o
def j4(a):
    V=voy(); L=V["23"]; sizes=[sum(len(l[0]) for l in q) for _,q in L]; N=sum(sizes); k=a[0]
    if k=="v": f=facts(V[a[1]],seed=5); return a,"facts again "+str({x:round(float(f[x]),3) for x in F+["pr"]})
    if k=="c": f=facts(pour(L,render(encode(a[1],a[2],sizes)[0],"voynote",model())),seed=5); return a,"facts again "+str({x:round(float(f[x]),3) for x in F+["pr"]})
    if k=="t": f=facts(pour(L,[join(w) for w in rd(f"recut/texts/{a[1]}.txt")])); return a,f"met {sum(ok(x,f[x]) for x in F)} missed {[x for x in F if not ok(x,f[x])]} pr {f['pr']:.2f}"
    if k=="pr":
        o=make(a[1],a[2],N,np.random.default_rng(1)); f=facts(pour(L,["w%dq"%x for x in o])); return a,f"repeated pairs x{f['pr']:.2f} word order {f['wo']:.3f}"
    if k=="p":
        o=pointer(a[1],sizes,a[2],a[3],np.random.default_rng(1)); P=pour(L,render(o,"voynote",model())); f=facts(P); s=ssum(slow(P,starts=1)); al=np.ones(N,bool); d=[np.unique([x//10**e%10 for x in o],return_inverse=True)[1] for e in(4,)]
        return a,f"met {sum(ok(x,f[x]) for x in F)} missed {[x for x in F if not ok(x,f[x])]} kinds {f['kinds']:.2f} top100 {f['top100']:.2f} order {f['wo']:.3f} pr {f['pr']:.2f} strongest blind slot {[round(float(x),2) for x in s[0][:4]]} true top digit {[round(float(kappa(d[0],al,l)),2) for l in LAGS]}"
if __name__=="__main__":
    V=voy(); al={c for h in V for w in flat(V[h]) for c in w}; h=[hash(c)%997 for c in al]; print("signs",len(al),"different hash values",len(set(h)))
    H={"number of e":lambda w:w.count("e"),"d":lambda w:int("d" in w)}; L=V["23"]
    for n,P in(("Voynich 1",V["1"]),("Voynich 2+3",L),("self-copying 1",pour(L,[join(x) for x in rd("recut/texts/selfcopy_1.txt")])),("self-copying 2",pour(L,[join(x) for x in rd("recut/texts/selfcopy_2.txt")]))):
        W=flat(P)
        for k,fn in H.items(): x=np.unique([fn(w) for w in W],return_inverse=True)[1]; print(n,k,[round(float(np.mean([kappa(x,np.ones(len(x),bool),q) for q in r])),3) for r in(range(1,2),range(4,7),range(16,25),range(80,121),range(400,601,5))],"(1, 5, 20, 100, 500 words apart, averaged round each)")
    J=[("v","1"),("v","23"),("c","c4","latin"),("t","selfcopy_1"),("t","selfcopy_2"),("t","seam_ZL_23_2")]+[("pr",la,k) for la in KEY for k in("reuse .8","reuse .85 + 25% nulls","uneven spellings (8)","uneven spellings (8) + 25% nulls","list + 40% nulls")]+[("p",la,p,q) for la in KEY for p,q in((.7,1.),(.8,1.),(.8,.5),(.85,1.),(.9,1.))]
    with Pool(4) as p:
        for a,s in p.imap(j4,J): print(a,s,flush=True)
