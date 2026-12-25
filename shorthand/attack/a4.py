"""Are the made-up shorteners like real shortened Latin? And Vienna 4135 with minims merged."""
import sys;sys.path[:0]=["shorthand/attack","shorthand","pixels","edges/fit"]
import json,numpy as np
from texts import *
from facts import facts
from recipes import G1
from a3 import R1,A,c,s
v=lambda k:np.array(R1[k]["v"],float);W=["Egerton","Platearius","Scot","Bacon"]
for V in("Vienna 4135 (Latin, real marks)","  same, mark = own sign","  same, marks removed"):
    x=v("S|"+V);z=[]
    for n,_ in G1:
        Q=np.array([v(f"R|{n}|{b}") for b in W]);d=np.maximum(np.maximum(Q.min(0)-x,x-Q.max(0)),0);z.append((int((d<=s).sum()),n))
    z.sort(reverse=True);print(V,"closest recipes (range of 4 Latin prose works):",z[:4],"plain",[a for a in z if a[1]=="Unshortened"])
t=str.maketrans({"m":"iii","n":"ii","u":"ii","v":"ii","ſ":"s","ı":"i"});t2=str.maketrans({"m":"iii","n":"ii","u":"ii","v":"ii","ſ":"s","f":"s","t":"c","y":"i","ı":"i","x":"r"})
L=[([w.translate(t) for w in l[0]],l[1],l[2]) for l in scribal("vienna4135","none")];L2=[([w.translate(t2) for w in l[0]],l[1],l[2]) for l in scribal("vienna4135","none")]
for n,q in(("Vienna, marks off, minims",L),("Vienna, marks off, minims, lookalikes merged",L2)):
    x=np.nanmean([facts(cut(q))[0],facts(cut(q,back=True))[0]],0);print(n,"main",c(x),"eva",c(x,"eva"),np.round(x,2).tolist())
