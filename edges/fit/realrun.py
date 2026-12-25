"""Practice kind 6: the seven real manuscripts, with placebos."""
import numpy as np,real,score
from score import table,full
def multi(pages,med,extra=(),**kw):
    """main and placebo widths on the lines"""
    for x in pages:
        L=x["lines"]
        for i,d in enumerate(L):
            n=d.get("nat",[d["W"]]); d["second"]=n[1] if len(n)>1 else np.nan
            d["own"]=L[i-1]["W"] if i else np.nan          # width of the line's own first word, seen from the next line
            for k in(2,3): d["down%d"%k]=L[i+k-1]["W"] if i+k-1<len(L) and L[i+k-1]["ok"] else np.nan
    s=[x["sheet"] for x in pages]; o={}
    for k in("W","second","own","down2","down3")+tuple(extra):
        T=table(pages,med,k,**kw); o[k]=full(T,s)
        if k=="W": o["P"]=full(T,s,which="P"); o["N"]=full(T,s,which="N")
    return o
def show(name,o):
    f=lambda v:"%+.3f [%+.3f,%+.3f] p %.3f"%(v["r"],v["lo"],v["hi"],v["p"])
    print("%-24s n %d units %d | M %s | P %+.3f N %+.3f | placebos: second word %+.3f, own first word %+.3f, two down %+.3f, three down %+.3f"%(name,o["W"]["n"],o["W"]["units"],f(o["W"]),o["P"]["r"],o["N"]["r"],*[o[k]["r"] for k in("second","own","down2","down3")]),"".join(" | %s %s"%(k,f(o[k])) for k in o if k not in("W","P","N","second","own","down2","down3")),flush=True)
if __name__=="__main__":
    for n in real.NAMES:
        pg,i=real.load(n); show(n,multi(pg,i["med"]))
        # lines ending in a likely split word taken out
        T=[]; 
        for x in pg:
            for a,b in zip(x["lines"],x["lines"][1:]): b["Wu"]=np.nan if a["split"] else b["W"]
        t=table(pg,i["med"],"Wu"); print("      without likely split words: n %d r %+.3f"%(len(t),score.link(t)))
