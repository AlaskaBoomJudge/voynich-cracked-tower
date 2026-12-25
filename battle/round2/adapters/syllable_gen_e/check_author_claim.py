"""Does the author's unedited program, on his own kind of split (whole book, even leaves -> odd leaves), do what he says? And does our layout version behave like it?"""
from syllable import *
P=str(B.parent/"replication/IT2a-n.txt")
def halves():
    D=[[],[]]; cur=[]; op=False; par=0
    for f,loc,lt,raw,meta in V.parse_ivtff(P):
        if re.sub(r"\d+$","",lt).lstrip("@+*&=")[:1]!="P": continue
        q=int(re.match(r"f?(\d+)",f)[1])%2
        st=raw.lstrip().startswith("<%>"); en=raw.rstrip().endswith("<$>")
        ws=[x.strip("-") for x in re.split(r"[.,\s]+",V.strip_markup(raw))]; ws=[x for x in ws if x and not re.search(r"[?!]",x) and not any(c in x for c in "[]{}()")]
        if not ws: continue
        if cur and (st or q!=par): D[par].append(cur); cur=[]
        par=q; cur.append(ws)
        if en: D[par].append(cur); cur=[]
    if cur: D[par].append(cur)
    return D
D=halves(); E,O=D; n=lambda d:sum(len(l) for p in d for l in p); print("words even, odd",n(E),n(O))
def t2(a,b):
    x,y=measure_document(a)[0],measure_document(b)[0]; return {k:(abs(x[k]-y[k])/abs(y[k])*100 if abs(y[k])>1e-9 else abs(x[k])*100) for k in y if k not in("lines","paras")}
for tr,te,nm in ((E,O,"even->odd"),(O,E,"odd->even")):
    print(nm,"real against real, tier 2 error %.2f"%(sum(t2(tr,te).values())/len(t2(tr,te))))
    g=ST.build([w for p in tr for l in p for w in l]); g=tune(g,tr,FROZEN)
    u=[];v=[]
    for s in FROZEN["seeds"]:
        a=ST.generate_matched(g,FROZEN,s,n(te)); b=g.document_on(shape(te),s,FROZEN); u.append((t2(a,te),error(features(a),features(te)))); v.append((t2(b,te),error(features(b),features(te))))
    for nn,q in (("his unedited document()",u),("our layout version",v)): print("  ",nn,"tier 2 error %.2f"%(sum(sum(x[0].values())/len(x[0]) for x in q)/3),"| both tiers %.2f"%(sum(x[1] for x in q)/3))
    fa,fb,fr=measure_document(a)[0],measure_document(b)[0],measure_document(te)[0]
    if tr is E:
        for k in fr: print("     %-30s real %8.3f his %8.3f ours %8.3f"%(k,fr[k],fa[k],fb[k]))
