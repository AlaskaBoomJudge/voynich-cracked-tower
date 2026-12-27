"""Shared loading. Own code. Units = folded sheets, running text only, sign pairs inside words, first and last word of a line left out."""
import sys,re,json; sys.path[:0]=["order","crazy/cloth-tune"]
import numpy as np; from collections import Counter,defaultdict
from lib import PG,M
def itpages():
    from load import signs
    P=defaultdict(list)
    for l in open("replication/IT2a-n.txt",encoding="utf8",errors="replace"):
        m=re.match(r"<(f\w+)\.\w+,.P.>\s*(.*)",l.rstrip("\n"))
        if not m: continue
        s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",m[2]); s=re.sub(r"<!.*?>","",s); s=re.sub(r"<->",".",s); s=re.sub(r"<[^>]*>|[{}']","",s); s=re.sub(r"@\d+;?","?",s)
        P[m[1]].append([signs(x) for x in re.split(r"[.,\s]+",s) if x])
    return P
def cnt(L):
    c=Counter()
    for l in L:
        for w in l[1:-1]: c.update(w[i:i+2] for i in range(len(w)-1) if "?" not in w[i:i+2])
