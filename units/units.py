import sys,os,re,math,random,collections,statistics as st
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,"..",x) for x in("fillers","spellings","assumptions","oddwords","lists")]
from fill import *
def bits(seqs,o):
    """bits a word on unseen halves, interpolated Witten-Bell"""
    tot=0;n=0
    for h in(0,1):
        C=[collections.defaultdict(collections.Counter) for _ in range(o+1)]
        for i,s in enumerate(seqs):
            if i//200%2!=h: continue
            s=("^",)*o+s+("$",)
            for j in range(o,len(s)):
                for k in range(o+1): C[k][s[j-k:j]][s[j]]+=1
        V=len(C[0][()])+1; mem={}
        def p(c,x):
            if (c,x) in mem: return mem[c,x]
            q=p(c[1:],x) if c else 1/V; d=C[len(c)].get(c)
            r=(d[x]+len(d)*q)/(sum(d.values())+len(d)) if d else q; mem[c,x]=r; return r
        for i,s in enumerate(seqs):
            if i//200%2==h: continue
            s=("^",)*o+s+("$",); tot-=sum(math.log2(p(s[j-o:j],s[j])) for j in range(o,len(s))); n+=1
    return tot
def join(w,u):
    out=[];i=0;k=len(u)
    while i<len(w):
        if w[i:i+k]==u: out.append(u); i+=k
        else: out.append(w[i]); i+=1
    return tuple(out)
def company(W,u):
    n=sum(join(w,u).count(u) for w in W)
    if n<60: return None
    r=[]
    for o in(1,2): r.append((bits([tuple(w) for w in W],o)-bits([join(w,u) for w in W],o))/n)
    return n,r[0],r[1]
def swap(W,u,L):
    """share of uses where replacing the unit by another single sign gives an attested word"""
    c=collections.Counter(W); a=b=0
    for w,k in c.items():
        j=join(w,u)
        if u not in j: continue
        i=j.index(u); hit=any("".join(j[:i])+x+"".join(j[i+1:]) in c for x in L if x!=u); a+=hit*k; b+=k
    return a/b if b else 0
def base(W):
    c=collections.Counter(x for w in W for x in w); L=[x for x,k in c.most_common() if k>.005*sum(c.values())]; return L,st.median(swap(W,x,L) for x in L[:14])
