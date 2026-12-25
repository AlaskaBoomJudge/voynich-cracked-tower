from units import *
def lines(path,h):
    d={}
    for l in open(os.path.join(odd.ROOT,path),encoding="latin-1"):
        m=re.match(r"<(f\w+)>\s*<!(.*?)>",l)
        if m: d=dict(re.findall(r"\$(\w)=(\w)",m[2])); continue
        m=re.match(r"<(f\w+)\.\d+\w*,.P\w>\s+(.*)",l)
        if not m or d.get("H")!=h or (h=="1")!=(d.get("L")=="A"): continue
        for s in m[2].split("<->"):
            s=re.sub(r"<.*?>","",s); s=re.sub(r"\[(.*?):.*?\]",r"\1",s); s=re.sub(r"@\d+;","*",s); s=re.sub(r"[{}'\s]","",s); t=[]
            for q in re.split(r"([.,])",s):
                t+= [q] if q in ".," else (list(odd.sq(q)) if re.fullmatch("[a-z]+",q) else ["*"] if q else [])
            yield [x for x in t if x]
P=["ee","in","ii","ai","ol","or","al","ar","dy","qo","ok","ot","ed","ey","ke","te","od","ld","lk","Cy","Ce","Co","eo","da","am","ir"]
for name,path in(("ZL","data/raw/zl/ZL3b-n.txt"),("IT","replication/IT2a-n.txt")):
    for h in "123":
        N=collections.Counter(); G={",":collections.Counter(),".":collections.Counter()}
        for t in lines(path,h):
            for i,x in enumerate(t[:-1]):
                if x in ".,*": continue
                y=t[i+1]
                if y in ".," and i+2<len(t) and t[i+2] not in ".,*": G[y][x,t[i+2]]+=1; N[x,t[i+2]]+=1
                elif y not in ".,*": N[x,y]+=1
        tot=sum(N.values()); L=collections.Counter(); R=collections.Counter()
        for (x,y),k in N.items(): L[x]+=k; R[y]+=k
        for g in ",.":
            if sum(G[g].values())<100: continue
            gl=collections.Counter(); gr=collections.Counter(); T=sum(G[g].values())
            for (x,y),k in G[g].items(): gl[x]+=k; gr[y]+=k
            # expected gaps for this pair: iterative fit of odds left x odds right
            a={x:1. for x in L}; b={y:1. for y in R}; r0=T/tot
            for _ in range(30):
                e=collections.Counter()
                for (x,y),k in N.items(): e[x]+=k*min(.98,r0*a[x]*b[y])
                for x in a: a[x]*=(gl[x]+.5)/(e[x]+.5)
                e=collections.Counter()
                for (x,y),k in N.items(): e[y]+=k*min(.98,r0*a[x]*b[y])
                for y in b: b[y]*=(gr[y]+.5)/(e[y]+.5)
            print(f"\n{name} scribe {h}, {'uncertain gaps' if g==',' else 'clear spaces'} ({T} of {tot} neighbours): pair  seen / expected from its two signs / uses")
            print("  ".join(f"{p}: {G[g][p[0],p[1]]}/{N[p[0],p[1]]*min(.98,r0*a.get(p[0],0)*b.get(p[1],0)):.1f}/{N[p[0],p[1]]}" for p in P if N[p[0],p[1]]>=30))
