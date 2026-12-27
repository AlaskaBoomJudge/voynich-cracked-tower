"""The cleaned text. python cleancore/core.py > cleancore/core.txt writes word counts only.
load(which) -> list of tokens (dicts) in page order. Every written word keeps its place, also the ones that are cut, so a cut always leaves a gap.
 b block, s sheet, leaf 0/1, side r/v, p page, l line in page, i place in line, w word in letters ('?' = not readable), why = '' if in the core, else reasons:
 T top line of a paragraph, F first / L last word of a line, D beside a drawing, U unsure sign"""
import re,json; from collections import Counter,defaultdict
FILES={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}
BL={"A-plants":"A plants","A-jars":"A jars","B-plants":"B plants","B-bathing":"B bathing","B-stars":"B stars"}; BLOCKS=list(BL.values())
SH={p:(s["k"],BL[s["g"]],s["fol"]) for s in json.load(open("oneline/sheets.json",encoding="utf8")) if s["g"] in BL for p in s["pages"]}
UN=(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("iin","M"),("qo","Q"),("ch","C"),("sh","S"),("in","N"))
def units(w):
    for a,b in UN: w=w.replace(a,b)
    return w
def line(s,strict=False):
    """-> [(word, reasons)]"""
    s=re.sub(r"<!.*?>","",s); s=s.replace("<->","|"); s=re.sub(r"<[^>]*>","",s).strip(); o=[]; parts=[x for x in s.split("|")]
    for k,x in enumerate(parts):
        t=[]; depth=0
        for m in re.finditer(r"((?:\[[^\]]*\]|[^.,\[])+)([.,]?)",re.sub(r"\s+","",x)): t.append((m[1],m[2]))
        for j,(r,e) in enumerate(t):
            why="U" if re.search(r"[\[?@*]",r) or strict and (e=="," or j and t[j-1][1]==",") else ""
            w=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",r); w=re.sub(r"[{}']","",w).lower()
            if not re.fullmatch("[a-z]+",w): w="?"; why="U"
            if (k and j==0) or (k<len(parts)-1 and j==len(t)-1): why+="D"
            o.append((w,why))
    if o: o[0]=(o[0][0],o[0][1]+"F"); o[-1]=(o[-1][0],o[-1][1]+"L")
    return o
def load(which="ZL",strict=False,minimum=60):
    T=[]; pg=None; n=0; fresh=True
    for r in open(FILES[which],encoding="utf8",errors="replace"):
        if m:=re.match(r"<(f\w+)>\s*<!",r): pg=m[1]; n=0; fresh=True; continue
        m=re.match(r"<f\w+\.\w+,.(P.)>\s*(.*)",r.rstrip())
        if not m or m[1] not in("P0","P1","Pb") or pg not in SH: continue
        top="<%>" in m[2] or fresh; fresh="<$>" in m[2]; k,b,fol=SH[pg]; f=int(re.match(r"f(\d+)",pg)[1])
        for i,(w,why) in enumerate(line(m[2],strict)): T.append(dict(b=b,s=k,leaf=fol.index(f),side=re.search("[rv]",pg)[0],p=pg,l=n,i=i,w=w,why=why+("T" if top else "")))
        n+=1
    c=Counter(t["s"] for t in T if not t["why"]); return [t for t in T if c[t["s"]]>=minimum]
if __name__=="__main__":
    for f in FILES:
        T=load(f); A=load(f,minimum=0); print(f"== {f}: words in paragraphs, in the core, and cut (a word can have more than one reason)")
        q=lambda X:f"{len(X):6d} full {sum(not t['why'] for t in X):6d} core | top line {sum('T' in t['why'] for t in X):5d}, first {sum('F' in t['why'] for t in X):5d}, last {sum('L' in t['why'] for t in X):5d}, drawing {sum('D' in t['why'] for t in X):5d}, unsure {sum('U' in t['why'] for t in X):5d}"
        print("all       ",q(T)); print("sheets under 60 core words, out:",sorted({t["s"] for t in A}-{t["s"] for t in T}) or "none")
        for b in BLOCKS:
            X=[t for t in T if t["b"]==b]; print(f"{b:10s}",q(X),"|",len({t["s"] for t in X}),"sheets"); D=defaultdict(lambda:[0,0])
            for t in X: D[t["s"]][0]+=1; D[t["s"]][1]+=not t["why"]
            print("    core/full by sheet: "+", ".join(f"{k} {v[1]}/{v[0]}" for k,v in D.items()))
