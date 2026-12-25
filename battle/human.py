"""Human gibberish beside the look-alike kind. Each writer is one page, so words are only compared within one writer. No rank."""
from kit import *; import zipfile
z=zipfile.ZipFile(ROOT/"data/raw/gibberish2022/gibberish_transcriptions.zip"); t=[]
for i,n in enumerate(sorted(z.namelist())):
    L=[tuple(re.findall(r"[^\W\d_]+",l.lower())) for l in z.read(n).decode("utf8","replace").splitlines()]; L=[(False,[tuple(w) for w in l]) for l in L if l]
    t.append(dict(key=n,pages=[dict(name=f"f{i+1}r",lines=L)]))
def show(name,t):
    m=measure(t,ref(t),set()); print(f"{name:32s}{len(T.words_of(t)):7d} words "+"  ".join(f"{k} {m.get(k,float('nan')):.2f}" for k in json.load(open(B/'tests.json',encoding='utf8'))["3"]))
show("human gibberish, 38 writers",t)
for g in("home","stars"): show("real, "+g,sheets(g))
r=random.Random(1); q=[dict(key=b["key"],pages=[dict(name=p["name"],lines=(lambda W:(lambda it:[(False,[next(it) for _ in l]) for _,l in p["lines"]])(iter(r.sample(W,len(W)))))([w for _,l in p["lines"] for w in l])) for p in b["pages"]]) for b in t]
show("same humans, words shuffled",q)
