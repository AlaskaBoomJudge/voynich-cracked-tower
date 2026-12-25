"""Pour another text into the Voynich's own pages, lines and paragraphs, word for word."""
import json,re,sys
from collections import Counter
j=json.load(open("tinyai/zl.json"))
def pour(name,w):
    it=iter(w); PG=[[n,[[[next(it) for _ in l],t,e] for l,t,e in L]] for n,L in j["PG"]]; json.dump(dict(PG=PG,meta=j["meta"]),open(f"tinyai/{name}.json","w"))
    W=[x for _,L in PG for l,_,_ in L for x in l]; print(name,"words",len(W),"signs",sum(map(len,W)),"kinds of words",len(set(W)),"kinds of signs",len(set("".join(W))),W[:25])
t=open("data/raw/medieval_books/latin_herbarium_egerton747.txt",encoding="utf8",errors="replace").read().lower().replace("j","i").replace("v","u")
w=[x for x in re.sub(r"[^a-z]+"," ",t[1500:]).split()]; print("read",len(w)); pour("latin",w)
n=open("recut/texts/naibbe.txt",encoding="utf8").read().split(); 
if len(n)>36000: pour("naibbe",n)
