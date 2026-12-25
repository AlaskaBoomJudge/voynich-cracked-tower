"""write.py A1 as_published|refitted|slots_off : 40 texts (seeds 1 to 40) into ../../texts/. Learns from work_<match>/corpus.json, sees only the layout file."""
import sys,json,random,re
from prepare import *; from load import skribe
m,ver=sys.argv[1:3]; NT=40; S,M=skribe(HERE/f"work_{m}"); lay=read(ROOT/f"battle/give/{m}.layout.txt",META[m[0]],words=False)
assert all(w=="x" for l in lay for w in l["ws"]); assert S.LEN_W and not S.SEC_E and not S.SEC_DY; assert not {l["page"] for l in lay}&{l["page"] for l in S.L_ALL}
kw={}
if ver=="refitted": kw=dict(famrep=json.load(open(HERE/f"work_{m}/scribe/famrep.json",encoding="utf8")))
if ver=="slots_off": M.slot_ok=lambda w:True; S.LEN_W=json.load(open(HERE/f"work_{m}/len_w_slots_off.json"))
run=lambda s,L:[l["ws"] for l in S.Escriba(**kw).write(seed=s,layout=L)]
# dummy test: other words in the layout must not change a letter
rng=random.Random(5); pool=[w for l in S.L_ALL for w in l["ws"]]; a=run(1,lay)
for f in (lambda:"qqqq",lambda:rng.choice(pool)): assert run(1,[{**l,"ws":[f() for _ in l["ws"]]} for l in lay])==a
assert run(1,lay)==a and run(2,lay)!=a
label={"as_published":"the author's settings as published","refitted":"word-family strengths refitted on the learning sheets with the author's own script","slots_off":"SIDE ROW, slot check switched off, our change"}[ver]
o=[f"# The skribe, by Quim Quadrada (quimqu), MIT, github.com/quimqu/voynich-scribe. {label}.",f"# round {m}, seeds 1 to {NT}. Slot file rebuilt by us from the learning sheets, see notes_skribe.md"]
for s in range(1,NT+1):
    G=run(s,lay); assert [len(x) for x in G]==[len(l["ws"]) for l in lay]; o.append(f"@text {s-1}"); sh=pg=None
    for l,ws in zip(lay,G):
        assert all(w and all(c in OK for c in w) for w in ws)
        if l["sheet"]!=sh: sh=l["sheet"]; o.append("@sheet "+sh)
        if l["page"]!=pg: pg=l["page"]; o.append("@page "+pg)
        o.append(("P " if l["ps"] else "L ")+" ".join(ws))
(HERE.parents[1]/f"texts/skribe_{ver}.{m}.txt").write_text("\n".join(o)+"\n",encoding="utf8"); print(m,ver,"ok, dummy test passed |",G[0],G[1])
