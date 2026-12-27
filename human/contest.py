"""Scores the frozen scribe once. contest.py main | off | det   (settings: human/frozen.json)"""
import sys; sys.path[:0]=["human","pen","battle/round3","battle","battle/round2"]
from ring import *; import scribe,pen,random,pickle,functools
D_=json.load(open(B/"results.json",encoding="utf8")); Z=json.load(open("human/frozen.json")); NAMES=("both","memory","eyes","none")
OFF={"1 familiar sign orders (one sign back only)":dict(order=1),"2 words flow into the next":dict(flow=0),"3 word sizes":dict(size=0),"5+6 looking and recalling":dict(look=0),"7 change on the way (copy exactly)":dict(pull=1e6),"8 look at another page":dict(other=0),"9+19 ruts":dict(rut=0),"10 avoid the start above":dict(above=0),"12 swap twins":dict(twin=0),"13 dress up paragraph starts":dict(para=0),"14 dress up top lines":dict(top=0),"15 special line starts":dict(first=0),"16 special line ends":dict(last=0),"17 shorten as room runs out":dict(room=0),"18 tire down the page":dict(tire=0),"19 carry ruts over":dict(carry=0),"20 slips":dict(slip=0)}
@functools.lru_cache(None)
def J_(r): learn,judged=halves(*ROUNDS[r]); return learn,judged,ref(judged),set(T.words_of(learn))
@functools.lru_cache(8)
def bk(r,o): return scribe.Scribe(scribe.read(B/f"give/{r}.learn.txt"),**dict(o))
def supply(t,learn):
    pg=[Counter(w for _,l in p["lines"] for w in l) for b in learn for p in b["pages"]]; return 100*float(np.mean([max(sum((c&q).values()) for q in pg)/c.total() for b in t for p in b["pages"] for c in [Counter(w for _,l in p["lines"] for w in l)]]))
def go(a):
    o,r,i=a; L,J,rj,kn=J_(r); b=bk(r,tuple(sorted(o.items()))); x=scribe.dump(b.write(scribe.read(B/f"give/{r}.layout.txt"),random.Random(700+i)),i); t=parse(x)[0]; return measure(t,rj,kn,9000+i),x,b.size,(copied(t,L) if i<6 else None),supply(t,L)
def play(p,o,n):
    R={}
    for r in ROUNDS: q=list(p.map(go,[(o,r,i) for i in range(n)])); R[r]=(board(D_["ruler"][r],[x[0] for x in q]),q)
    return R
line=lambda n,R:f"{n:44s} {np.mean([b['total'] for b,_ in R.values()]):.1f} {[round(b['total']) for b,_ in R.values()]} | "+" ".join(f"{KN[k]} {np.mean([b['kinds'][k] for b,_ in R.values()]):.0f};" for k in range(1,8))
if __name__=="__main__":
    c=sys.argv[1]; Path("human/texts").mkdir(exist_ok=True)
    if c=="det":
        from judge2 import job as dj,total
        with ProcessPoolExecutor(6) as p:
            for i,r,o in p.map(dj,[(n,r,False,parse(Path(f"human/texts/{n}.{r}.txt").read_text(encoding="utf8"))[:20],True) for n in NAMES for r in ROUNDS]): print(i,r,"detective right %.1f%%"%(100*np.mean([total(x) for x in o["plain"]])),"families"," ".join(f"{f}:{np.mean(o['fam'][k]):.2f}" for k,f in enumerate(FAM_)) if (FAM_:=("signs","pairs","triples","joins","places","neighbors","sums")) else "",flush=True)
        sys.exit()
    out={}
    with ProcessPoolExecutor(9) as p:
        for n,o in ([(n,Z[n]) for n in NAMES] if c=="main" else [(k,{**Z["both"],**v}) for k,v in OFF.items()]):
            R=play(p,o,40 if c=="main" else 16); print(line(n,R),flush=True); out[n]={r:b for r,(b,_) in R.items()}
            if c=="main":
                for r,(b,q) in R.items(): Path(f"human/texts/{n}.{r}.txt").write_text(f"# human scribe, {n}\n"+"".join(x[1] for x in q),encoding="utf8"); L,J,_,_=J_(r); z=np.mean([x[3] for x in q if x[3]],axis=0); print(f"   {r}: table {q[0][2]} | runs of 4+ copied {z[1]:.1f}%, one sign slack {z[3]:.1f}% (real {copied(J,L)[3]:.1f}) | one page supplies {np.mean([x[4] for x in q]):.0f}% (real {supply(J,L):.0f}%)",flush=True)
    pickle.dump(out,open(f"human/contest_{c}.pkl","wb"))
