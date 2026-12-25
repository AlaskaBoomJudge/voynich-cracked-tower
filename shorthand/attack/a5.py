"""Confirm the top mixes on three unused Latin works."""
import sys;sys.path[:0]=["shorthand/attack","shorthand","pixels","edges/fit"]
from a2 import *
import a3
M=[n for n in a3.R if n.startswith("mix")];top=[]
for a in("main","eva"): top+=sorted(M,key=lambda n:-a3.c(a3.md(a3.R[n],CHOOSE),a))[:5]
for n in dict.fromkeys(top):
    d=a3.R[n]["d"];V={b:score(b,d) for b in NEW};x=np.nanmedian(list(V.values()),0);y=a3.md(a3.R[n],CHOOSE);print(n,"choosing main/eva",a3.c(y),a3.c(y,"eva"),"| new works main/eva",a3.c(x),a3.c(x,"eva"),"| each",[a3.c(q) for q in V.values()],"entropy",round(x[0],2),flush=True)
