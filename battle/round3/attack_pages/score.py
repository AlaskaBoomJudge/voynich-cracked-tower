"""score.py ids : VAR from the environment. 34 tests (12 texts) and detective (6 texts) for the newcomers, against the stored rulers of round2/kestrel_attack/pages. Control: Kestrel's first two texts must give the stored numbers. -> s/<VAR>.pkl"""
import sys; from pathlib import Path; MY=Path(__file__).resolve().parent; sys.dont_write_bytecode=True; sys.path.insert(0,str(MY.parents[1]/"round2/kestrel_attack/pages"))
from cfg import *; import detective as D_
def tx(i,r): return load(i,r) if i=="kestrel" else parse((MY/f"texts/{VAR}.{i}.{r}.txt").read_text(encoding="utf8"))
_h={};_t={}
def H(r):
    if r not in _h:
        L,J=halves(*STD[r]); F=lambda x:(lambda c:(np.array([s for s,_ in c]),[D_.feats(l) for _,l in c]))(D_.chunks_(x,150,False,True)); _h[r]=(L,J,ref(J),set(T.words_of(L)),F(J),F)
    return _h[r]
def one(a):
    w,i,r,k=a; L,J,rj,v,(gr,Fr),F=H(r)
    if (i,r) not in _t: _t.clear(); _t[i,r]=tx(i,r)
    t=_t[i,r][k]
    if w=="m": return a,measure(t,rj,v,9000+k)
    gf,Ff=F(t); S=D_.Space(Fr+Ff); return a,100*D_.total(D_.loso(S(Fr),gr,S(Ff),gf,S.fam,.3))
if __name__=="__main__":
    t0=time.time(); (MY/"s").mkdir(exist_ok=True); f=MY/f"s/{VAR}.pkl"; O=pickle.load(open(f,"rb")) if f.exists() else dict(M={},D={}); I=[i for i in ["kestrel"]+sys.argv[1].split(",") if (i,RS[0]) not in O["M"]]
    for i in I:
        for r in RS:
            x=tx(i,r); lay=lambda t:[(p["name"],ps,len(l)) for b in t for p in b["pages"] for ps,l in p["lines"]]; w=lay(halves(*STD[r])[1]); assert len(x)==12 and all(lay(t)==w for t in x),(i,r); n=len({json.dumps(t) for t in x}); n==12 or print("only",n,"different texts",i,r)
    M=defaultdict(list);D=defaultdict(list); J=[(w,i,r,k) for i in I for r in RS for w,n in (("m",2 if i=="kestrel" else 12),("d",2 if i=="kestrel" else 6)) for k in range(n)]
    with ProcessPoolExecutor(4) as p:
        for a,m in p.map(one,J,chunksize=3): (M if a[0]=="m" else D)[a[1],a[2]].append(m)
    if "kestrel" in I:
        Q=pickle.load(open(PG_:=MY.parents[1]/f"round2/kestrel_attack/pages/w/{VAR}/score.pkl","rb")); d=pickle.load(open(PG_.parent/"det.pkl","rb")); eq=lambda x,y:all(x.get(k)==y.get(k) or (x[k]!=x[k] and y[k]!=y[k]) or abs(x[k]-y[k])<=1e-6*max(1,abs(y[k])) for k in ALL if k in x or k in y)
        print(VAR,"control, Kestrel as stored: tests",[sum(eq(x,y) for x,y in zip(M["kestrel",r],Q["M"]["kestrel",r])) for r in RS],"of 2, detective",[sum(abs(x-y)<1e-6 for x,y in zip(D["kestrel",r],d["kestrel",r])) for r in RS],"of 2",flush=True)
    O["M"].update(M); O["D"].update(D); pickle.dump(O,open(f,"wb")); print(VAR,I,round(time.time()-t0),"s",flush=True)
