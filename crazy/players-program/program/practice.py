from run import *
import ast,glob
LOG=os.path.join(os.path.dirname(os.path.abspath(__file__)),"practice.txt")
Z="data/raw/zl/ZL3b-n.txt"; f1=voy(Z,"1");f23=voy(Z,"23")
def pour(frame,words):
    o=[];i=0
    for sh,p,segs in frame:
        q=[]
        for g in segs: q.append([words[(i+k)%len(words)] for k in range(len(g))]);i+=len(g)
        o.append((sh,p,q))
    return o
def flat(L): return [x for l in L for s in l[2] for x in s if x]
def nest(frame,words,rate=.05,lost=0.,hide=False,seed=0,depthmax=5):
    """paragraph by paragraph: openers and closers nested to depth 5, everything closed by the end"""
    r=np.random.default_rng(seed);it=iter(words*3);par=defaultdict(int)
    for sh,p,g in frame: par[p]+=sum(map(len,g))
    seq={}
    for p,n in par.items():
        s=[];d=0
        for k in range(n):
            left=n-k
            if left<=d: s.append("YY" if not hide else "z"+next(it));d-=1
            elif d<depthmax and left>d+2 and r.random()<rate: s.append("XX" if not hide else "k"+next(it));d+=1
            elif d>0 and r.random()<rate*.7: s.append("YY" if not hide else "z"+next(it));d-=1
            else: s.append(next(it))
        s=[next(it) if ((x in("XX","YY") or (hide and x[0] in "kz")) and r.random()<lost) else x for x in s]; seq[p]=iter(s)
    return [(sh,p,[[next(seq[p]) for _ in g] for g in segs]) for sh,p,segs in frame]
def code(maxw=20000):
    """functions of Python's own library, brackets as words of their own"""
    import tokenize,io,inspect
    o=[];n=0;p=0
    for fi,f in enumerate(["argparse.py","tarfile.py","typing.py","inspect.py","zipfile/__init__.py"]):
        path=os.path.join(os.path.dirname(os.__file__),f)
        if not os.path.exists(path): continue
        src=open(path,encoding="utf8").read();L=src.split("\n")
        for nd in ast.walk(ast.parse(src)):
            if isinstance(nd,ast.FunctionDef) and nd.end_lineno-nd.lineno>5:
                p+=1
                try: tk=[t.string for t in tokenize.generate_tokens(io.StringIO("\n".join(l[nd.col_offset:] for l in L[nd.lineno-1:nd.end_lineno])).readline) if t.type in(tokenize.NAME,tokenize.OP,tokenize.NUMBER)]
                except Exception: continue
                for i in range(0,len(tk),8): o.append((p//6,p,[tk[i:i+8]]))
                n+=len(tk)
                if n>maxw: return o
    return o
if __name__=="__main__":
    done=open(LOG,encoding="utf8").read() if os.path.exists(LOG) else ""
    lat=flat(plain("recut/texts/latin_clean.txt")); K=int(sys.argv[1]) if len(sys.argv)>1 else 99
    J=[]
    for nm,fr in(("1",f1),("2+3",f23)):
        J+=[(f"FIND nested Latin, frame {nm}",lambda fr=fr:nest(fr,lat)),(f"FIND same, 10% lost, frame {nm}",lambda fr=fr:nest(fr,lat,lost=.1)),(f"FIND same, 25% lost, frame {nm}",lambda fr=fr:nest(fr,lat,lost=.25)),(f"FIND hidden in signs, frame {nm}",lambda fr=fr:nest(fr,[x for x in lat if x[0] not in"kz"],hide=True)),(f"FIND sparse 2%, frame {nm}",lambda fr=fr:nest(fr,lat,rate=.02))]
    J+=[("FIND Python code",code)]
    # not to be found: poured into the page frame of the book, so paragraphs have its lengths
    for i in(1,2,3): J+=[(f"NOT join-only fake 1 no {i}",lambda i=i:pour(f1,flat(plain(f"recut/texts/seam_ZL_1_{i}.txt")))),(f"NOT join-only fake 2+3 no {i}",lambda i=i:pour(f23,flat(plain(f"recut/texts/seam_ZL_23_{i}.txt"))))]
    for n in("texts/selfcopy_1","texts/selfcopy_2","texts/naibbe","texts/latin_clean","texts/german_clean","texts/italian_clean","texts/spanish_clean","texts3/F065_book","texts3/F137_magic","texts3/Paris_fr.","texts3/Vienna_2875","texts3/latin_egerton","texts3/latin_torrella"): J+=[(f"NOT {n}",lambda n=n:pour(f23,flat(plain(f"recut/{n}.txt"))))]
    J+=[("NOT Vergil",lambda:plain("data/raw/latin_verse/vergil_georgics.txt")),("NOT Macer",lambda:plain("data/raw/medieval_books/latin_macer_floridus.txt")),("NOT hymns",lambda:plain("data/raw/latin_verse/hymns.txt"))]
    for n,f in J:
        if n in done: continue
        test(n,f(),K,log=LOG)
