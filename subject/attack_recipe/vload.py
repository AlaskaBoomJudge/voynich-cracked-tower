"""Voynich paragraph words (no paragraph top lines, no first or last word of a line), grouped by whole sheet or quire. Same reading as pixels/dig.py"""
import re,os
from core import join
Rt=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..")
raw=open(Rt+"/data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace").read()
meta={m[1]:dict(re.findall(r"\$(\w)=(\w)",m[2])) for m in re.finditer(r"(?m)^<(f[^.>,\s]+)>\s*<!([^>]*)>",raw)}
PG=[];cur=None
for l in raw.split("\n"):
    m=re.match(r"<(f[^.>,\s]+)>",l)
    if m: cur=(m[1],[]); PG.append(cur); continue
    m=re.match(r"<f[^>]*?,[@+*=&~/!]*(P\w*)[^>]*>\s*(.*)",l)
    if not m: continue
    t=m[2]; top="<%>" in t; t=re.sub(r"<->",".",t); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","?",t); t=re.sub(r"[{}']","",t); q=[join(x) for x in re.split(r"[.,\s]+",t) if x]
    if q: cur[1].append((q,top))
def table(h,l,kinds,quire):
    D={}
    for n,L in PG:
        m=meta.get(n,{})
        if m.get("H")!=h or m.get("L")!=l or m.get("I") not in kinds: continue
        u=[w for q,top in L if not top for w in q[1:-1] if "?" not in w]; k=(m["I"],m["Q"]+("" if quire and m["Q"]!="S" or quire and m["I"]=="H" else m.get("B","?"))) 
        D.setdefault(k,[]).extend(u)
    return D
def units(h,l,kinds,quire): return [u for _,u in sorted(table(h,l,kinds,quire).items()) if len(u)>=100]
