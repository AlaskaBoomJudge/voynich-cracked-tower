"""The run of t in both readings, by scribe (loader of choice/base.py: running text of scribes 1 to 3)."""
import sys; sys.path[:0]=["choice","mind/attack"]; import base
from text2 import test,np
for src in("ZL","IT"):
    O=[]
    for n,L in base.load(src):
        c=[]
        for l in L:
            if l["top"]: c=[]
            elif not l["end"]: c.append(l["w"][:-1])
            if l["end"] or l is L[-1]:
                if len(c)>=3: O.append((n,base.sheet(n),base.META[n]["H"],c))
                c=[]
    for z in("t","k","d"): print(src,z,{h:"%+.3f z %.1f p %.4f (%d)"%test([o for o in O if h=="all" or o[2]==h],z,None) for h in("all","1","2","3")},flush=True)
