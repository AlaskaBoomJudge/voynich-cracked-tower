"""Shared set-up of the attack. Matches: A1..B2 (the contest), D1*/D2* (same sheets dealt at random), P1/P2 (practice pages)."""
import sys,os; sys.dont_write_bytecode=True; sys.path[:0]=["human/attack_program","human","pen","battle/attack","battle/round2","battle"]
from lib import *
import scribe,pen,json,pickle,random,functools,time
import numpy as np
from collections import Counter,defaultdict
from concurrent.futures import ProcessPoolExecutor
HERE=Path("human/attack_program"); W2=Path("battle/round2/attack/w"); FZ=json.load(open("human/frozen.json"))
MAIN=["A1","A2","B1","B2"]; PR=["P1","P2"]; DEAL=[f"D{d}{m}" for d in (1,2) for m in MAIN]
def where(r):
    if r in MAIN: return ({"A":"home","B":"stars"}[r[0]],int(r[1])-1,Path("battle/give"),r)
    if r in PR: return ("bath",int(r[1])-1,Path("battle/round2/kestrel_attack/pages/w/s2/give"),"B"+r[1])
    return ({"A":"home","B":"stars"}[r[2]]+"~"+r[1],int(r[3])-1,W2/f"deal{r[1]}/give",r[2:])
@functools.lru_cache(None)
def info(r):
    g,q,d,n=where(r); L,J=ring.halves(g,q); return L,J,ref(J),set(T.words_of(L)),scribe.read(d/f"{n}.learn.txt"),scribe.read(d/f"{n}.layout.txt")
_R=json.load(open("battle/results.json",encoding="utf8"))["ruler"]
def ruler_of(r):
    if r in MAIN: return _R[r]
    if r in PR: return pickle.load(open("pen/s2.pkl","rb"))["B"+r[1]][0]
    return json.load(open(HERE/"rulers.json"))[r]
# --- my own scoring: points per test, mean per kind, mean of seven kinds
SGN={"join_kind":-1,"pairs_js":1,"first_js":1,"last_js":1,"par_js":1}; TK=json.load(open("battle/tests.json",encoding="utf8")); NAMES_=[k for i in map(str,range(1,8)) for k in TK[i]]
def mypts(R,m):
    o=[]
    for k in NAMES_:
        z0,e,_=R[k]; v=m.get(k,float("nan")); z=(v-z0)/e
        if z!=z: o.append(0.); continue
        if k in SGN and z*SGN[k]<=0: z=0
        o.append(float(np.clip((4-abs(z))/3,0,1)))
    return o
IX=[[NAMES_.index(k) for k in TK[str(i)]] for i in range(1,8)]
def kinds(P): P=np.asarray(P); return 100*np.stack([P[...,i].mean(-1) for i in IX],-1)
def tot(P): return kinds(P).mean(-1)
# --- variants of the program
class Fix(scribe.Scribe):
    """gives 'word after a word ending in x' its own drawer (in the original it shares one with 'second sign after a first sign x')"""
    def ctx(s,q,prev):
        c=super().ctx(q,prev)
        if len(q)==1 and s.o["flow"]: c[-1]=("prev",prev)
        return c
@functools.lru_cache(12)
def book(r,key):
    o=dict(key); fix=o.pop("FIX",0); drop=o.pop("DROP",0); b=(Fix if fix else scribe.Scribe)(info(r)[4],**o)
    if drop:
        for t in [b.C]+list(b.P.values()):
            for c in list(t):
                for x in [x for x,n in t[c].items() if n<=drop]: del t[c][x]
                if not t[c]: del t[c]
        b.size=sum(len(c) for c in b.C.values())+sum(len(c) for p in b.P.values() for c in p.values())
    return b
def go(a):
    o,r,seed=a; b=book(r,tuple(sorted(o.items()))); t=parse(scribe.dump(b.write(info(r)[5],random.Random(seed)),0))[0]; return mypts(ruler_of(r),measure(t,info(r)[2],info(r)[3],seed+5)),b.size
def play(p,V,rs,n,base,show=True):
    """V: name -> options. -> name -> array (match, text, test)"""
    J=[(o,r,base+i) for o in V.values() for r in rs for i in range(n)]; M=list(p.map(go,J,chunksize=2)); out={}; k=0
    for v in V:
        P=np.array([m[0] for m in M[k:k+len(rs)*n]]).reshape(len(rs),n,-1); size=[M[k+j*n][1] for j in range(len(rs))]; k+=len(rs)*n; out[v]=P
        if show: t=tot(P); print(f"{v:46s} {t.mean():5.1f}  matches {np.round(t.mean(1),1)}  text spread {t.std(1).mean():.1f}  kinds {np.round(kinds(P).mean((0,1))).astype(int)}  table {size}",flush=True)
    return out
