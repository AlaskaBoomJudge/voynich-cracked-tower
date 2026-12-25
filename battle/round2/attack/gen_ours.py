"""gen_ours.py BASE N : round one's eight programs, dummy words in place of the judged ones"""
from cfg import *; from store import OLD
def one(a):
    i,r,s=a; L,J=halves(*STD[r]); J=dummy(J); _h=ring.halves; ring.halves=lambda g,q:(L,J)
    try: t=make1(OLD[i],r,s)
    finally: ring.halves=_h
    return normal(t)
if __name__=="__main__":
    base,n=int(sys.argv[1]),int(sys.argv[2]); give(); S={r:dict(markelov=msettings(r),tune=lib.tune_(halves(*STD[r])[0])) for r in RS}; print(VAR,{r:(len(T.words_of(halves(*STD[r])[0])),len(T.words_of(halves(*STD[r])[1])),S[r]["markelov"][2],S[r]["tune"]) for r in RS},flush=True)
    J=[(i,r,base+k) for i in OLD for r in RS for k in range(n)]
    with ProcessPoolExecutor(int(os.environ.get("PR",3)),initializer=init,initargs=(S,{})) as p: X=list(p.map(one,J,chunksize=4))
    D=defaultdict(list); [D[i,r].append(x) for (i,r,_),x in zip(J,X)]
    for (i,r),x in D.items(): FILE(i,r).write_text(dump(x),encoding="utf8")
