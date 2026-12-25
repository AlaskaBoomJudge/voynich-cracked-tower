"""Skribe in one work folder. sk_run.py DIR LAYOUT OUT BASE N [json: settings per text, list]. His files unedited; the wrapper is ours."""
import sys,json; from pathlib import Path
sys.dont_write_bytecode=True
AD=Path(__file__).resolve().parents[1]/"adapters/skribe"; sys.path.insert(0,str(AD))
from prepare import read,META,OK; from load import skribe
d,lay,out,base,n=Path(sys.argv[1]),sys.argv[2],Path(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); m=d.name[-2:]
S,M=skribe(d); L=json.load(open(lay)) if lay.endswith(".json") else read(lay,META[m[0]],words=False); P=json.load(open(sys.argv[6])) if len(sys.argv)>6 else [{}]*n
assert S.LEN_W and not {l["page"] for l in L}&{l["page"] for l in S.L_ALL}; o=[]
for i in range(n):
    G=S.Escriba(**P[i]).write(seed=base+i,layout=L); o.append(f"@text {i}"); sh=pg=None
    for l,g in zip(L,G):
        assert len(g["ws"])==len(l["ws"])
        if l["sheet"]!=sh: sh=l["sheet"]; o.append("@sheet "+sh)
        if l["page"]!=pg: pg=l["page"]; o.append("@page "+pg)
        o.append(("P " if l["ps"] else "L ")+" ".join(g["ws"]))
out.write_text("\n".join(o)+"\n",encoding="utf8")
