"""Why does Vienna 4135 tie its words so weakly? Done after seeing its score, so this is exploration."""
from scribal import *
import unicodedata as U
from medvoy import HID
Z=zipfile.ZipFile(SC+"vienna4135/cod4135.zip"); P=[n for n in sorted(Z.namelist()) if n.endswith(".xml") and "/page/" in n and "sample" not in n]
pg={n:join(page(Z.read(n))) for n in P}
def cat(ns): return [((n,a),w) for n in ns for a,w in pg[n]]
def cov(s): c=collections.Counter(w for _,w in s); return f"100 commonest cover {100*sum(v for _,v in c.most_common(100))/len(s):4.1f}% | kinds {len(c)} | used once {100*sum(v==1 for v in c.values())/len(c):.0f}% of kinds"
bare=lambda s:[(a,y) for a,w in s if (y:="".join(c for c in U.normalize("NFD",w) if not U.combining(c)))]
bone=lambda s:[(a,y) for a,w in s if (y:=re.sub("[^a-z]","","".join(c for c in U.normalize("NFD",w) if not U.combining(c)).replace("v","u").replace("j","i")))]
lat=lambda f,n=21700:[(i//8,w) for i,w in enumerate(flatb(f))][:n]
def flatb(f): from_=__import__("medvoy"); return [w for _,x in from_.book(f) for w in x]
def rep(n,s,k=N):
    k=min(k,len(s)); q=stretches(s,k); print(f"{n:52s} {k:6d} | tie {np.mean([tie(x) for x in q]):6.1f} | shuffled {np.mean([tie(x,shuf=1) for x in q]):5.1f} | {cov(q[0])}",flush=True)
full=cat(P); fin=cat([n for n in P if "/Final/" in n]); don=cat([n for n in P if "/Done/" in n])
print(len(P),"pages; Final",len(fin),"words; Done",len(don))
rep("Vienna 4135 as written",full); rep("  marks over letters dropped",bare(full)); rep("  only plain letters kept",bone(full)); 
print("page  words  creator"); 
for n in P[:]:
    t=Z.read(n).decode("utf8"); m=re.search(r"<Creator>(.*?)</Creator>",t); 
    if n in P[:3]: print(n[-40:],len(pg[n]),m and m[1], re.findall(r"<TranskribusMetadata[^>]*>",t)[:1])
for k in(5500,): rep(f"checked pages only",fin,k); rep("unchecked pages",don,k); rep("Voynich ZL 2+3",VS["ZL","23"],k); rep("Voynich ZL 1",VS["ZL","1"],k); rep("Egerton herbal, Latin, abbreviations expanded",lat("latin_herbarium_egerton747"),k)
print("other Latin, abbreviations written out by the editors")
for f in HID["latin"]: rep("  "+f[6:],lat(f))
rep("Voynich ZL 2+3",VS["ZL","23"]); rep("Voynich ZL 1",VS["ZL","1"])
# which common words, and how many spellings has one word?
c=collections.Counter(w for _,w in full); print([f"{w} {v}" for w,v in c.most_common(60)])
b=collections.defaultdict(collections.Counter)
for (_,w),(_,y) in zip(full,[(a,"".join(x for x in U.normalize('NFD',w) if not U.combining(x))) for a,w in full]): b[y][w]+=1
for y,v in sorted(b.items(),key=lambda t:-sum(t[1].values()))[:22]: print("  ",y,dict(v.most_common(7)))
us=collections.Counter()
for n in P: us[re.search(r'userId="(\d+)"',Z.read(n).decode("utf8"))[1]]+=len(pg[n])
print("copyists (words each):",sorted(us.values(),reverse=True))
O="../recut/texts2"; os.makedirs(O,exist_ok=True)
def put(n,s):
    L=collections.OrderedDict()
    for a,w in s[:N]: L.setdefault(a,[]).append(w)
    open(f"{O}/{n}.txt","w",encoding="utf-8",newline="\n").write("\n".join(" ".join(x) for x in L.values()))
nfc=lambda s:[(a,U.normalize("NFD",w)) for a,w in s]
put("vienna4135_aswritten",nfc(full)); put("vienna4135_bare",bare(full))
for n,t,f in M[1:]: put(re.sub(r"\W+","_",n).lower(),nfc(join(f())) if "4135" not in n else nfc(full))
