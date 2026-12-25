"""Added AFTER seeing the result. (a) would split words be seen in Voynich-like text? (b) how sloppy must a whole-word copyist be to hide the link?"""
import re,random,numpy as np,score
import practice; from practice import *
o,inf=build("ZL","3","S"); sh=shape(o,inf["med"]); r=random.Random(5)
src=open("after.py",encoding="utf8").read(); g=src[src.index("def glue"):src.index("for n in real.NAMES")]; from collections import Counter; exec(g)
for q in(.25,1.0):
    for nm in("selfcopy","seam"): 
        for _ in range(2): glue(pour(sh,stream(nm,inf["nat"],inf["med"],r),3,inf["med"],inf["gap"],inf["resid"],r,q=q),"%s, split %.0f%%"%(nm,100*q))
code=open("practice.py",encoding="utf8").read()
for sdt in(8,16,24,32,45):
    ns={"__name__":"x","__file__":practice.__file__}; exec(code.replace("2:12+rn(0,8)","2:12+rn(0,%d)"%sdt),ns)
    Z=[ns["one"](sh,("selfcopy","seam")[i%2],2,inf,r,i,199) for i in range(12)]; a=np.array([z[0]["r"] for z in Z])
    print("whole-word copyist, stopping point wobbles by %d units (typical word 45): r mean %.3f range %.3f to %.3f, found %.0f%%, raggedness P %.1f N %.1f (Voynich 8.9 and 22.6)"%(sdt,a.mean(),a.min(),a.max(),100*np.mean([z[0]["p"]<=.01 for z in Z]),*np.mean([z[3] for z in Z],0)),flush=True)
