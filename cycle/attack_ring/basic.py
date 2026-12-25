from base import *
import time
# facts: parser check (independent parse), group sizes, inflation of planted totals
def own(which,h,sty):
    out={};cur=None
    for l in open(os.path.join(R,SRC[which]),encoding="utf8",errors="replace"):
        if re.match(r"<f\w+>",l): cur=l.split(">")[0][1:]; at=l; continue
        if l[:2]!="<f" or cur is None: continue
        loc,t=l.split(">",1); typ=loc.split(",")[1][1:]
        if typ[0]!="P" or "<%>" in t: continue
        t=re.sub(r"<!.*?>","",t).replace("<->","."); t=re.sub(r"<.*?>","",t); w=[x for x in re.split(r"[.,\s]+",t) if x]
        if "$H="+h in at and "$L="+sty in at: out[cur]=out.get(cur,0)+max(0,len(w)-2)
    return {k:v for k,v in out.items() if v>=30}
for w in SRC:
    for n,h,s in(("1A","1","A"),("2B","2","B"),("3B","3","B")):
        G=Group(w,n); o=own(w,h,s); g={p["name"]:sum(map(len,p["L"])) for p in G.P}; print(w,n,G.n,len(o),"same pages",set(o)==set(g),"words",sum(g.values()),sum(o.values()),"median",np.median(list(g.values())),"true total T %.2f noise per page %.2f"%(G.T,np.median(G.Z.shape[1]/(G.NA+G.NB))),"sheets",len(set(G.sheets)),"kinds",dict(Counter(p["kind"] for p in G.P)))
G=Group("ZL","23B"); print("23B scribes",Counter(p["h"] for p in G.P))
for n in("1A","23B"):
    G=Group("ZL",n)
    for k,kw in(("pagewise",{}),("drift",{}),("wheel",dict(share=.9,K=12)),("unrelated",dict(share=.9,K=7))):
        print(n,k,kw,"total after planting / target: %.2f"%np.mean([trace(*G.make(k,np.random.default_rng(900+i),**kw),G.Z)/G.T for i in range(12)]))
    r=np.random.default_rng(1); t=time.time(); score(G.CA,G.CB,G.Z,G.sheets,r,both=False); print("ring only %.1fs"%(time.time()-t))
G=Group("ZL","all"); print("all: style marks",Counter(p["sty"] for p in G.P),"scribes",Counter(p["h"] for p in G.P))
