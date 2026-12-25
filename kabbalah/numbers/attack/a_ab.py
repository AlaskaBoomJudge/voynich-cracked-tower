"""A/B size of sign difference between first and second half of a text coded by place in a word list"""
import sys; sys.path[:0]=["kabbalah/numbers","pixels","numerals"]
from gem import *
V=voy(); v=[w for _,L in V["3"] for l in L for w in l]; vn=notation(v)[1]
for n,x in(("Hebrew",hebrew()[:21000]),("Latin",book("latin_herbarium_egerton747")[2000:23000])):
    a={w:i+1 for i,w in enumerate(sorted(set(x)))}; f={w:i+1 for i,w in enumerate(dict.fromkeys(x))}
    for t,d in(("alphabetical",a),("first use",f)):
        print(n,t,"list size",len(d),*("%s %.0f"%(k,1000*js(signs([g(d[w]) for w in x[:10500]]),signs([g(d[w]) for w in x[10500:]]))) for k,g in(("Hebrew",heb),("Greek",grk),("Roman",roman),("Voy",vn))))
