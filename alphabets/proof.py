import sys,os,random,collections,importlib.util as iu; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","units"))
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from bill import *
def texts():
    s=iu.spec_from_file_location("units_proof",os.path.join(H,"..","units","proof.py")); m=iu.module_from_spec(s); s.loader.exec_module(m); return m.txt
def design(W,r):
    c=[x for x,_ in collections.Counter("".join(W)).most_common()]; G="abcdefghijklmnopqrstuvwxyz"; base=c[:14]; M={}; left=c[:20]; r.shuffle(left)
    comp=left[:7]; single=[x for x in c if x not in comp]; gl=dict(zip(single,G)); com=[gl[x] for x in single[:6]]
    for x in comp:
        while True:
            y=r.choice(com)*r.choice((2,2,3)) if r.random()<.5 else "".join(r.sample(com,2))
            if y not in M.values(): break
        M[x]=y
    for x in single: M[x]=gl[x]
    var={x:M[x].upper() for x in r.sample(c[:16],3)}; trig={x:set(r.sample(c[:16],6)) for x in var}; return M,var,trig,comp
def job(a):
    n,seed=a; W=texts()(n)[:9000]; r=random.Random(seed); M,var,trig,comp=design(W,r); T=[]
    for w in W:
        t=[]
        for i,x in enumerate(w):
            f=M[x]
            if x in var and r.random()<(.85 if i and w[i-1] in trig[x] else .1): f=var[x]
            t.append((M[x],f))
        T.append(tuple(t))
    cm=collections.Counter(x for t in T for x,_ in t); L=[x for x,_ in cm.most_common(16)]; pairs=collections.Counter((a[0],b[0]) for t in T for a,b in zip(t,t[1:])); p6={p for p,_ in pairs.most_common(6)}
    def merged(k):
        q=r.sample(L,2*k); m={b:a for a,b in zip(q[::2],q[1::2])}; return lambda t:[(m.get(u,u),f) for u,f in t]
    def joinp(P):
        def g(t):
            out=[];i=0
            while i<len(t):
                if i+1<len(t) and (t[i][0],t[i+1][0]) in P: out.append((t[i][0]+t[i+1][0]+"+",t[i][1]+t[i+1][1])); i+=2
                else: out.append(t[i]); i+=1
            return out
        return g
    raw=lambda t:[(c,c) for _,f in t for c in f]; hf=set(M[x] for x in comp[:3])
    half=lambda t:[y for u,f in t for y in (((u,f),) if len(u)==1 or u in hf else tuple((c,c) for c in f))]
    novar=lambda t:[(f,f) for _,f in t]
    rj={p for p in r.sample([p for p,_ in pairs.most_common(60)],8)}
    P={"truth":list,"raw glyphs":raw,"half the truth":half,"forms kept apart":novar,"4 pairs merged":merged(4),"1 pair merged":merged(1),"6 common pairs joined":joinp(p6),"8 random joins":joinp(rj)}
    return n,seed,{k:best(T,f) for k,f in P.items()}
if __name__=="__main__":
    J=[(n,s) for s in range(4) for n in("Pliny","Italian","German","Caesar")]; W=collections.defaultdict(list)
    with Pool(6) as p:
        for n,s,R in p.imap(job,J):
            print(n,s,{k:(round(v["total"],2),v["order"]) for k,v in R.items()},flush=True)
            for k,v in R.items():
                if k!="truth": W[k].append((v["total"]-R["truth"]["total"],v["o1"]-R["truth"]["o1"],v["o2"]-R["truth"]["o2"]))
    print("\nrival: share of trials the truth is cheaper, best context | 1 unit back | 2 units back; mean extra bits a word")
    for k,v in W.items(): print(f"{k:24s}",[round(sum(x[i]>0 for x in v)/len(v),2) for i in range(3)],[round(sum(x[i] for x in v)/len(v),2) for i in range(3)])
