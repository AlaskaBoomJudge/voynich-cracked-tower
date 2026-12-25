"""Practice cases (books, disguises, fakes); results to practice.jsonl. The Voynich itself is only in voynich.py."""
import os,sys,json,time
os.environ["OMP_NUM_THREADS"]=os.environ["OPENBLAS_NUM_THREADS"]="1"
from lib import *
from multiprocessing import Pool
HERE="middles/inflection/"; SH={"s1":("1A",),"s2":("2B",),"s3":("3B",),"all":("1A","2B","3B")}
def shape(k): return pick(voy(),SH[k])
def two(l): # one translator, two subjects: law (Leviticus, Numbers, Deuteronomy) on scribe 2's plant pages, Acts and letters on the bath pages
    P=[p for p in shape("s2") if p[2] in "HB"]; A=bible(l,("LEV","NUM","DEU")); B=bible(l,("ACT","ROM","1CO","2CO")); o=[]
    for s,src in(("H",A),("B",B)): o+=pour([p for p in P if p[2]==s],mid(src,size([p for p in P if p[2]==s])))
    return o
def build(c):
    k,sh,nm,x=c; P=shape(sh)
    if k=="book": return pour(P,mid(BOOKS[nm][1](),size(P),x))
    if k=="two": return two(nm)
    if k in("spell","abbrev","merge","abbrev+spell","abbrev+merge"):
        w=mid(BOOKS[nm][1](),size(P),.5)
        for f in k.split("+"): w=dict(spell=lambda w:spell(w,x),abbrev=lambda w:abbrev(w,x),merge=lambda w:merge(w,12))[f](w)
        return pour(P,w)
    if k in("parts","chain","copy"):
        B=P if nm=="Voynich" else pour(P,mid(BOOKS[nm][1](),size(P),.5)); return dict(parts=f_parts,chain=f_chain,copy=f_copy)[k](B,x)
    if k=="selfcite":
        from make import join
        return pour(P,[join(w) for w in open(RAW+f"rt2026/data__controls__selfcitation__selfcite_seed{x}.txt",encoding="utf8").read().split()])
def score(P,rule,seed=0): 
    T=Tok(P,rule); a=testA(T,seed=seed); return dict(n=T.n,A={str(k):v for k,v in a.items()},B2=testB(T,seed=seed),B1=testB(T,seed=seed,tail=1),C=testC(T,seed=seed),S=testS(T,seed=seed),kinds=[len(set(z)) for z in(T.a,T.m,T.e)],ends=Counter(T.e).most_common(16),noend=float(np.mean([z=="" for z in T.e])))
def job(cr):
    c,r=cr; t=time.time()
    try: o=score(build(c),r)
    except Exception as e: o=dict(error=repr(e))
    o.update(case=c,rule=r,sec=round(time.time()-t)); return o
def cases():
    C=[]
    for b in BOOKS: C+=[("book","s2",b,.15),("book","s3",b,.8)]
    for l in("Latin","German","English","Italian","Finnish","Turkish"): C.append(("two","s2",l,0))
    for b in("Latin herbal","Latin Pliny","Italian Crescenzi","English gospels"):
        for d in("spell","abbrev","merge","abbrev+spell","abbrev+merge"):
            if b[:5]=="Latin" or d in("spell","merge"): C.append((d,"s2",b,1))
    for k in("parts","chain","copy"):
        for s in("s1","s2","s3"): C+=[(k,s,"Voynich",i) for i in range(1,7)]
        C+=[(k,"s2","Latin herbal",i) for i in(1,2)]
    C+=[("selfcite","s2","-",i) for i in(1,2,3)]
    D=[("book","all",b,.5) for b in BOOKS if "as written" not in b]+[(d,"all",b,1) for b in("Latin herbal","Latin Pliny") for d in("spell","abbrev","merge","abbrev+spell")]+[(k,"all","Voynich",i) for k in("parts","chain","copy") for i in(1,2,3)]+[("selfcite","all","-",i) for i in(1,2,3)]
    return C+D
if __name__=="__main__":
    f=HERE+"practice.jsonl"; done=set()
    if os.path.exists(f): done={json.dumps([d["case"],d["rule"]]) for d in map(json.loads,open(f,encoding="utf8")) if "error" not in d}
    J=[(c,r) for c in cases() for r in("blunt","learned") if json.dumps([c,r]) not in done]; print(len(J),"jobs",flush=True)
    with Pool(4) as p, open(f,"a",encoding="utf8") as g:
        for o in p.imap_unordered(job,J): g.write(json.dumps(o,default=float,ensure_ascii=False)+"\n"); g.flush()
