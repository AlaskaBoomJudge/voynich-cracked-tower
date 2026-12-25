"""Rerun of the study's shape table (its own seeds), Voynich and chains, unrounded; and signs needed by Hebrew numbers"""
import sys; sys.path[:0]=["kabbalah/numbers","pixels","numerals"]
from shape import *
if __name__=="__main__":
    C=corpora()
    for n in ("VOYNICH 1","Chain of 1","VOYNICH 2","Chain of 2","VOYNICH 3","Chain of 3"):
        print(n,{v:[round(100*job((n,C[n],v,s))[5],1) for s in (1,2)] for v in("A3 Heb+thous","A4 free6","B4","B5")},"signs in all",len(set("".join(C[n]))),flush=True)
