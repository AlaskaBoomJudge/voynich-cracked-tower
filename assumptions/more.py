from spaces import *
from multiprocessing import Pool
def g4(L,seed=1,reps=3):
    rng=random.Random(seed); r=cross(L,(0,4)); s=[cross([rng.sample(l,len(l)) for l in L],(0,4)) for _ in range(reps)]
    return (r[0]-r[4])-st.mean(x[0]-x[4] for x in s)
def change(L,f):
    o=[[x for x in (f(w,i) for i,w in enumerate(l)) if x] for l in L]; return [l for l in o if len(l)>1]
def edits(L):
    c=collections.Counter(x for l in L for w in l for x in w); n=sum(c.values()); E={"nothing":lambda w,i:w}
    for x in [x for x,k in c.items() if k>.008*n]: E["drop "+x]=(lambda y:lambda w,i:w.replace(y,""))(x)
    return E
def vedits(L):
    E=edits(L); E["e-runs to one e"]=lambda w,i:re.sub("e+","e",w); E["i-runs to one i"]=lambda w,i:re.sub("i+","i",w)
    E["t=k, sh=ch, p=f=k"]=lambda w,i:w.translate(str.maketrans("tpfSTPF","kkkCKKK")); E["first sign of line"]=lambda w,i:w[1:] if i==0 else w
    E["first q"]=lambda w,i:w[1:] if w[0]=="q" else w; E["last y"]=lambda w,i:w[:-1] if w[-1]=="y" else w; return E
def job(a): n,k,L=a; return n,k,g4(L),sum(map(len,L))
def pl(w,sh,rng): return ["".join(c+("#" if rng.random()<sh else "") for c in x) for x in w]
if __name__=="__main__":
    J=[]; rng=random.Random(4); P=lines(controls.words("data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"))
    for sh in (.1,.3):
        Q=[pl(l,sh,rng) for l in P]; n=f"Pliny with filler # after {sh:.0%} of letters"; J+=[(n,k,change(Q,f)) for k,f in edits(Q).items() if k in("nothing","drop #","drop e","drop i","drop s","drop t","drop a","drop r")]
    for t,p in (("ZL","data/raw/zl/ZL3b-n.txt"),("IT","replication/IT2a-n.txt")):
        for h in "123": L=vlines(p,h); J+=[(f"Voynich scribe {h}, {t}",k,change(L,f)) for k,f in vedits(L).items()]
    R=collections.defaultdict(list)
    with Pool(4) as pool:
        for n,k,g,c in pool.imap_unordered(job,J): R[n].append((g,k,c))
    for n in dict.fromkeys(j[0] for j in J):
        b=[g for g,k,_ in R[n] if k=="nothing"][0]; print(f"{n}: nothing dropped {b:+.3f} | "+", ".join(f"{k} {g:+.3f} ({g/b-1:+.0%})" for g,k,_ in sorted(R[n],reverse=True) if k!="nothing"),flush=True)
