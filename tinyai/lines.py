"""Lines kept whole, their order shuffled inside the page (ordinary lines only; paragraph tops and ends stay put)."""
import json,random
j=json.load(open("tinyai/zl.json")); r=random.Random(7); mv=tot=0
for _,L in j["PG"]:
    i=[k for k,q in enumerate(L) if not q[1] and not q[2]]; p=i[:]; r.shuffle(p); old=[L[k][0] for k in p]; tot+=len(L); mv+=sum(a!=b for a,b in zip(i,p))
    for k,w in zip(i,old): L[k][0]=w
json.dump(j,open("tinyai/zl_lines.json","w")); print("lines moved",mv,"of",tot)
