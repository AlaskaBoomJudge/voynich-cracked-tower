"""Held-out half of the plant pages, balanced by language A/B and scribe. Fixed seed. Written before any result of this brief."""
import re,random,collections,os
D={}
for l in open("data/raw/zl/ZL3b-n.txt",encoding="latin-1"):
    m=re.match(r"<(f\w+)>\s*<!(.*?)>",l)
    if m: D[m[1]]=dict(re.findall(r"\$(\w)=(\w)",m[2]))
G=collections.defaultdict(list)
for f,d in D.items():
    if d.get("I")=="H": G[d.get("L","?"),d.get("H","?")].append(f)
r=random.Random(20261223); out=[]
for k in sorted(G):
    v=sorted(G[k]); r.shuffle(v); n=len(v)//2+(len(v)%2 and r.random()<.5); out+=[(f,k) for f in v[:n]]; print(k,len(v),"held out",n)
open("guides/heldout.txt","w").write("# held-out plant pages, seed 20261223\n"+"\n".join(sorted(f for f,_ in out))+"\n"); print(len(out),"of",sum(map(len,G.values())))
