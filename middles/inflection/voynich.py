"""The Voynich itself, by the rules in PROTOCOL.md. Results to voynich.jsonl; 'IT' and 'joined' are the repeat checks."""
from run import *
def text(k,sh):
    P=pick(voy("IT" if k=="IT" else "ZL"),SH[sh])
    if k=="joined": P=[(n,h,s,[[re.sub(r"e{2,}",lambda m:"23456789"[min(len(m[0])-2,7)],re.sub(r"i+n",lambda m:"NMWXYZ"[min(len(m[0])-2,5)],w)) for w in l] for l in L]) for n,h,s,L in P]
    return P
def vjob(c):
    k,sh,r=c; o=score(text(k,sh),r); o.update(case=["voynich",sh,k,0],rule=r); return o
if __name__=="__main__":
    J=[(k,s,r) for k in sys.argv[1:] for r in("blunt","learned") for s in("all","s2","s3","s1")]
    with Pool(4) as p, open(HERE+"voynich.jsonl","a",encoding="utf8") as g:
        for o in p.imap_unordered(vjob,J): g.write(json.dumps(o,default=float,ensure_ascii=False)+"\n"); g.flush()
