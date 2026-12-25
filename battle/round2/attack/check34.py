"""check34.py [ids...] : checklist (same 34 tests, same marks; ruler made again for this variant) -> w/<VAR>/score.pkl (every single measure)"""
from cfg import *
OURS=["skribe","drift","echo","big","stream","e3","markelov","markelov_rep","chain","syll","shuffled","e3_pub"]
_c={}
def one(a):
    i,r,k=a
    if (i,r) not in _c: _c.clear(); _c[i,r]=load(i,r)
    if ("h",r) not in _h: L,J=halves(*STD[r]); _h["h",r]=(ref(J),set(T.words_of(L)))
    rj,v=_h["h",r]; return a,measure(_c[i,r][k],rj,v,9000+k)
_h={}
def table(D,ids,out=print):
    R,M=D["R"],D["M"]
    for i in ["REAL"]+ids:
        b={r:board(R[r],M[i,r] if i!="REAL" else [{k:v[2] for k,v in R[r].items()}]) for r in RS if i=="REAL" or (i,r) in M}
        if b: P=np.mean([totals(M[i,r] if i!="REAL" else [{k:v[2] for k,v in R[r].items()}],R[r]).mean(0) for r in b],axis=0); out(f"{i:14s} {np.mean([x['total'] for x in b.values()]):5.1f} "+str([round(x["total"]) for x in b.values()])+" | "+" ".join(f"{KN[k][:9]} {np.mean([x['kinds'][k] for x in b.values()]):.0f}" for k in range(1,8))+f" | without paragraph tops {np.mean([np.mean([x['kinds'][k] for k in range(1,8) if k!=6]) for x in b.values()]):.1f}")
if __name__=="__main__":
    ids=sys.argv[1:] or OURS; f=W/"score.pkl"; t0=time.time(); D=pickle.load(open(f,"rb")) if f.exists() else dict(M={},R={})
    J=[(i,r,k) for i in ids for r in RS if FILE(i,r).exists() for k in range(FILE(i,r).read_text(encoding="utf8").count("@text"))]
    with ProcessPoolExecutor(int(os.environ.get("PR",3))) as p:
        if not D["R"]: D["R"]={r:ruler(p,*halves(*STD[r]),UNIT(r)) for r in RS}
        M=defaultdict(list); [M[a[0],a[1]].append(m) for a,m in p.map(one,J,chunksize=4)]
    D["M"].update(M); pickle.dump(D,open(f,"wb")); print("##",VAR,"texts",{k:len(v) for k,v in list(D["M"].items())[:1]},round(time.time()-t0),"s"); table(D,[i for i in dict.fromkeys(list(OURS)+ids) if any((i,r) in D["M"] for r in RS)])
