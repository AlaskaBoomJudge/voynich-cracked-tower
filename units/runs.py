from units import *
import importlib.util as _u; _s=_u.spec_from_file_location("units_proof",os.path.join(os.path.dirname(os.path.abspath(__file__)),"proof.py")); known=_u.module_from_spec(_s); _s.loader.exec_module(known)
def runs(W):
    d=collections.defaultdict(collections.Counter)
    for w in W:
        for m in re.finditer(r"(.)\1*",w): d[m[1]][len(m[0])]+=1
    return d
sh=lambda c:" ".join(f"{k}:{c[k]}" for k in range(1,6))+f"  double/single {c[2]/max(1,c[1]):.2f}"
def vlines(path,h):
    d={}
    for l in open(os.path.join(odd.ROOT,path),encoding="latin-1"):
        m=re.match(r"<(f\w+)>\s*<!(.*?)>",l)
        if m: d=dict(re.findall(r"\$(\w)=(\w)",m[2])); continue
        m=re.match(r"<(f\w+)\.\d+\w*,.P\w>\s+(.*)",l)
        if not m or d.get("H")!=h or (h=="1")!=(d.get("L")=="A"): continue
        for s in m[2].split("<->"):
            s=re.sub(r"<.*?>","",s); s=re.sub(r"\[(.*?):.*?\]",r"\1",s); s=re.sub(r"@\d+;","*",s); s=re.sub(r"[{}'\s,]","",s)
            for q in s.split("."):
                if re.fullmatch("[a-z]+",q): yield q
if __name__=="__main__":
    ratio=[]
    for n in known.F:
        W=known.txt(n)
        if W is None: print("no text",n); continue
        r=sorted(((c[2]/max(1,c[1]),x,sum(c.values())) for x,c in runs(W).items() if sum(c.values())>=100),reverse=True); ratio+=[a for a,_,_ in r]
        print(n,len(W),"words; highest double/single:",[(x,round(a,2)) for a,x,_ in r[:4]])
        c=[x for x,_ in collections.Counter("".join(W)).most_common(16)]; out=[]
        for i in range(1,12,2):
            for y in (c[3],c[8],c[14]):
                if y!=c[i]: k=runs([w.replace(c[i],y+y) for w in W])[y]; out.append((c[i]+">"+y+y,round(k[2]/max(1,k[1]),2)))
        print("   planted:",out)
        if n in("Pliny","Caesar"): print("   i n u m as bare strokes:",sh(runs([w.translate({ord("i"):"|",ord("n"):"||",ord("u"):"||",ord("v"):"||",ord("m"):"|||"}) for w in W])["|"]))
    print("real letters checked",len(ratio),"double beats single in",sum(a>1 for a in ratio))
    for name,p in(("ZL","data/raw/zl/ZL3b-n.txt"),("IT","replication/IT2a-n.txt")):
        for h in "123":
            W=list(vlines(p,h)); print(f"\n{name} scribe {h}, {len(W)} words"); d=runs(W); print("   e:",sh(d["e"])); print("   i:",sh(d["i"]))
            print("   others:",[(x,round(c[2]/max(1,c[1]),3)) for x,c in d.items() if x not in "ei" and sum(c.values())>=100 and c[2]/max(1,c[1])>.01])
            for a,b in(("a","n"),("a","r"),("a","l"),("o","n")): print("   ",a+"_"+b,{k:sum(len(re.findall(f"{a}i{{{k}}}{b}",w)) for w in W) for k in range(5)})
            for b in("k","t","h"): print("    after",b,{k:sum(len(re.findall(f"{b}e{{{k}}}(?!e)",w)) for w in W) for k in range(1,5)})
            nx={k:collections.Counter(m[1] for w in W for m in re.finditer(f"(?<!e)e{{{k}}}([^e]|$)",w)) for k in(1,2,3)}; print("    what follows e, ee, eee (%):",{k:{(x or "end"):round(100*v/sum(c.values())) for x,v in c.most_common(5)} for k,c in nx.items() if c})
