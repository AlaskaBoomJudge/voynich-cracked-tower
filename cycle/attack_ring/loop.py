from plant import *
from practice import BOOK
need={n:int((grp(n).NA+grp(n).NB).sum()) for n in("1A","1H","2B","23B","all")}; print("words needed",need)
for b in BOOK+["recut/texts/selfcopy_1.txt","recut/texts/naibbe.txt","recut/texts/seam_ZL_1_1.txt","recut/texts/seam_ZL_23_1.txt"]:
    n=len([w for w in words(b) if w]); print(b.split("/")[-1],n,"repeats itself in:",[k for k,v in need.items() if v>n])
from collections import defaultdict
M=json.load(open("../ring/marks.json")); D=defaultdict(list)
for f in("../ring/practice.jsonl","../ring/practice_half.jsonl"):
    for l in open(f,encoding="utf8"):
        r=json.loads(l)
        if r["cl"]=="no": D[r["g"]].append((r["states"],os.path.basename(r["k"])))
for g,v in D.items(): print(g,"mark now",round(M[g]["states"]),"top:",[(round(a),b[:22]) for a,b in sorted(v,reverse=True)[:9]])
