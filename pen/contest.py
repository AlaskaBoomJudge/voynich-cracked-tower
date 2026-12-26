import os,sys; sys.path[:0]=["pen","battle","battle/round2"]
from ring import *; import pen,random,pickle,functools
D_=json.load(open(B/"results.json",encoding="utf8"))
V=dict(full={},no_stack=dict(stack=0),no_look_back=dict(reuse=0),no_join_rule=dict(pw=0),no_line_rules=dict(lines=0,avoid=0),no_paragraph_rules=dict(para=0),common_parts_only=dict(cut=2))
@functools.lru_cache(None)
def J_(r): learn,judged=halves(*ROUNDS[r]); return learn,judged,ref(judged),set(T.words_of(learn))
def supply(t,learn):
    pg=[Counter(w for _,l in p["lines"] for w in l) for b in learn for p in b["pages"]]; o=[]
    for b in t:
        for p in b["pages"]:
            c=Counter(w for _,l in p["lines"] for w in l); o.append(max(sum((c&q).values()) for q in pg)/c.total())
    return 100*float(np.mean(o))
def go(a):
    v,r,i=a; L,J,rj,kn=J_(r); b=pen.Book(pen.read(B/f"give/{r}.learn.txt"),**V[v]); x=pen.dump(b.write(pen.read(B/f"give/{r}.layout.txt"),random.Random(700+i)),i); t=parse(x)[0]
    return measure(t,rj,kn,9000+i),x,b.size,(copied(t,L) if i<8 and v=="full" else None),supply(t,L)
if __name__=="__main__":
    out={}
    with ProcessPoolExecutor(5) as p:
        for v in V:
            n=40 if v=="full" else 12; bs=[]
            for r in ROUNDS:
                q=list(p.map(go,[(v,r,i) for i in range(n)])); b=board(D_["ruler"][r],[x[0] for x in q]); bs.append(b)
                if v=="full":
                    (B/f"round2/texts/pen.{r}.txt").write_text("# pen-and-paper rules\n"+"".join(x[1] for x in q),encoding="utf8"); L,J,_,_=J_(r); c=np.mean([x[3] for x in q if x[3]],axis=0)
                    print(f"  {r}: {b['total']:.1f} kinds {[round(x) for x in b['kinds'].values()]} | handbook {q[0][2]} entries | in copied runs {c[1]:.1f}% / one sign slack {c[3]:.1f}% (real pages {copied(J,L)[1]:.1f} / {copied(J,L)[3]:.1f}) | one page supplies {np.mean([x[4] for x in q]):.0f}% (real {supply(J,L):.0f}%)",flush=True)
            out[v]=bs; print(f"{v:20s} {np.mean([b['total'] for b in bs]):.1f} {[round(b['total']) for b in bs]} | "+" ".join(f"{KN[k]} {np.mean([b['kinds'][k] for b in bs]):.0f};" for k in range(1,8)),flush=True)
    pickle.dump(out,open("pen/contest.pkl","wb"))
