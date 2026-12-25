import sys; sys.path.insert(0,"../words")
from words import *
raw=open(rp("data/raw/zl/ZL3b-n.txt"),encoding="utf8",errors="replace").read()
meta={m[1]:dict(re.findall(r"\$(\w)=(\w)",m[2])) for m in re.finditer(r"(?m)^<(f[^.>,\s]+)>\s*<!([^>]*)>",raw)}
D=voy()
for g in (("1","A","H"),("1","A","P"),("1","A","T"),("2","B","H"),("2","B","B"),("2","B","T"),("3","B","H"),("3","B","S"),("3","B","P"),("3","B","T")):
    print(g,{k:len(v) for k,v in D[g].items()})
print([(p,d.get("Q"),d.get("B"),d.get("I"),d.get("L"),d.get("H")) for p,d in meta.items() if d.get("Q") in "OPQRSTMN"])
