"""Do rare signs fall where writing is quick (low on the page, mid-line) or where it is dressed up (paragraph tops)? ZL3b, running text only.
odd = a numbered rare sign (@nnn;) or one of the letters b j u v x z. Joined signs in {} are counted apart. Chance: the same number of odd words dropped at random on the same page."""
import re,random,collections,json
LOC=re.compile(r"^<(f\d+[rv]\d?)\.(\d+)[a-z]?,([^>]*?)(P[01b-z]?)>\s+(.*)$"); pg=collections.OrderedDict(); end=True; codes=collections.Counter(); where=collections.defaultdict(list)
for r in open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace"):
    m=LOC.match(r.rstrip())
    if not m: continue
    t=re.sub(r"<!.*?>","",m[5]); t=re.sub(r"\[([^\]:]*):[^\]]*\]",r"\1",t); first="<%>" in t or m[1] not in pg; t=re.sub(r"<[%$]>","",t); w=[x for x in re.split(r"[.,]|<->|<~>",t) if x]; pg.setdefault(m[1],[]).append((first,w,m[2]))
def odd(w): return re.findall(r"@\d+;|[bjuvxz]",re.sub(r"\{[^}]*\}",lambda k:"".join(re.findall(r"@\d+;",k[0])),w))
W=[]
for p,L in pg.items():
    if len(L)<6: continue
    for i,(f,l,n) in enumerate(L):
        for j,w in enumerate(l):
            o=odd(w); W.append((p,i/(len(L)-1),f,j==0,j==len(l)-1,bool(o)))
            for c in o: codes[c]+=1; where[c].append(f"{p}.{n} {w}")
g=random.Random(1); P=collections.defaultdict(list)
for x in W: P[x[0]].append(x)
F={"paragraph top line":lambda x:x[2],"first word of other lines":lambda x:x[3] and not x[2],"last word of other lines":lambda x:x[4] and not x[2],"bottom third of page (not top lines)":lambda x:x[1]>2/3 and not x[2],"top third of page (not top lines)":lambda x:x[1]<1/3 and not x[2]}
print(len(W),"words,",sum(x[5] for x in W),"with an odd sign, on",len({x[0] for x in W if x[5]}),"of",len(P),"pages")
for n,f in F.items():
    ob=sum(x[5] and f(x) for x in W); s=[]
    for _ in range(1000): s.append(sum(sum(f(x) for x in g.sample(v,k)) for v in P.values() if (k:=sum(x[5] for x in v))))
    s.sort(); print(f"  {n:40s} {ob:4d}  chance {sum(s)/1000:.1f} [{s[25]}, {s[975]}]")
print("commonest",codes.most_common(25)); print("kinds",len(codes),"seen once",sum(v==1 for v in codes.values()))
pc=collections.Counter(x[0] for x in W if x[5]); print("pages with most",[(p,c,len(P[p])) for p,c in pc.most_common(10)])
for c,_ in codes.most_common(6): print(c,where[c][:8])
