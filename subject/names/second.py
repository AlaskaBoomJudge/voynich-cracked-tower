"""second reading (IT2a) and the star pages looked at more closely. Headers (scribe, style, kind) from ZL."""
import re,core; from core import *
R0=Rt+"/replication/IT2a-n.txt"
def it(h,l,kind,unit):
    z=open(Rt+"/data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace").read(); meta={m[1]:dict(re.findall(r"\$(\w)=(\w)",m[2])) for m in re.finditer(r"(?m)^<(f[^.>,\s]+)>\s*<!([^>]*)>",z)}
    U=[];ids=[];cur=None
    for x in open(R0,encoding="utf8",errors="replace"):
        m=re.match(r"<(f[^.>,\s]+)\.[^,>]*,([^>]*)>\s*(.*)",x)
        if not m or "P" not in m[2]: continue
        g=meta.get(m[1],{})
        if (g.get("H"),g.get("L"),g.get("I"))!=(h,l,kind): continue
        t=m[3]; top="<%>" in t; t=re.sub(r"<->",".",t); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","?",t); t=re.sub(r"[{}']","",t)
        if cur!=m[1] or unit=="par" and top: U.append([]); ids.append(m[1]); cur=m[1]
        U[-1]+=[join(w) for w in re.split(r"[.,\s]+",t) if w and "?" not in w]
    k=[i for i,u in enumerate(U) if len(u)>=(30 if unit=="page" else 12)]; return [U[i] for i in k],[ids[i] for i in k]
def pull(U,r,R=2000,l="stem"): o=stats(U,l)[2]; return round(float((1+sum(stats(shift(U,r),l)[2]>=o-1e-12 for _ in range(R)))/(R+1)),4)
if __name__=="__main__":
    r=np.random.default_rng(8)
    for sec,k in SEC.items():
        D={"page":40,"par":20}[k[3]]
        for n,(U,ids) in dict(ZL=voynich(*k),IT=it(*k)).items(): print(f"{sec:34s}{n} {len(U)} units {sum(map(len,U))} words: borders {border(U,[list(range(len(U)))],D,r,10000)} leaf {border(U,groups(ids,k[3]),D,r,10000)} pull {pull(U,r)} exact {pull(U,r,l='exact')}",flush=True)
    U,ids=voynich(*SEC["stars, scribe 3 B, pages"])
    print("star pages, one left out, pull:",[(ids[i],pull(U[:i]+U[i+1:],r,300)) for i in range(len(U))])
    for j,w,n,N,s,p,_ in sorted(specials(U,"exact",2),key=lambda x:-x[4])[:10]: print(ids[j],w,n,"of",N,"places",p,"page length",len(U[j]),"other pages",{ids[i]:u.count(w) for i,u in enumerate(U) if u.count(w) and i!=j})
