"""is a blend that works evidence of a swap? same fit on fakes with no swap at all, and on planted one- and two-source swaps. Weight on the two biggest X."""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from fair import *
from swap import boost
def top2(r):
    return r
def run(a,c,ref):
    r=blend(a,c,["al"],ref,X); w=Counter()
    for t in r[4]:
        if t[0]!="keep": w[t[1]]+=t[-1]
    return r[2],r[3],sum(v for _,v in w.most_common(2)),tuple(k for k,_ in w.most_common(2))
for g in("A1","S3"):
    R=b.ref([g]); print(g,"LEAF",[run(a,c,R) for a,c in((b.v,b.r),(b.r,b.v))])
    for nm in("no swap","one source","two sources"):
        o=[]
        for i in range(0,len(b.blocks[g])-1,2):
            ref=b.ref([g],{(g,i),(g,i+1)}); z=b.blocks[g][i:i+2]
            if nm=="no swap": z=[boost(x,ref,.32) for x in z]
            elif nm=="one source": z=[plant(x,"ol" if g=="A1" else "ed",.32) for x in z]
            else:
                for x,rt in((("ol",.17),("or",.32)) if g=="A1" else (("ed",.2),("ar",.32))): z=[plant(y,x,rt) for y in z]
            o.append(run(*z,ref))
        print(" ",nm,"judged after median %.3f max %.3f | weight on top two X median %.2f range %.2f-%.2f"%(np.median([x[1] for x in o]),max(x[1] for x in o),np.median([x[2] for x in o]),min(x[2] for x in o),max(x[2] for x in o)),Counter(k for x in o for k in x[3]).most_common(4))
