"""Makes the shuffled sheets. where_*.png: signs named, group hidden (is the marker between the named signs?). blind_*.png: nothing named, other order (is there a word space?)."""
from sheet import *
A,P=load(); R={(r["p"],r["line"]):r for r in pickle.load(open("squeeze/strips.pkl","rb"))}
rng=np.random.default_rng(11); q=[]
for g,n in(("a",999),("d",999),("b",90),("c",90),("d2",40)):
    v=[i for i,d in enumerate(P) if d["grp"]==g]; q+=[v[i] for i in rng.permutation(len(v))[:n]]
q=[q[i] for i in rng.permutation(len(q))]; it=lambda i:(R[A[P[i]["li"]]["p"],A[P[i]["li"]]["line"]],A[P[i]["li"]],P[i]); key=lambda i:(P[i]["p"],P[i]["loc"],int(P[i]["j"]))
def T(o,d): j=d["j"]; return un(o["w"][max(0,j-4):j+1])+" ^ "+un(o["w"][j+1:j+5])
S=60
for k in range(0,len(q),S): sheet([it(i) for i in q[k:k+S]],f"squeeze/_where_{k//S+1}.png",text=T,cols=6)
v={g:[i for i in q if P[i]["grp"]==g] for g in "abcd"}; b=v["a"][:110]+v["d"][:80]+v["b"][:55]+v["c"][:55]; b=[b[i] for i in rng.permutation(len(b))]
rep=[b[i] for i in rng.permutation(len(b))[:60]]
for k in range(0,len(b),S): sheet([it(i) for i in b[k:k+S]],f"squeeze/_blind_{k//S+1}.png",cols=6)
sheet([it(i) for i in rep],"squeeze/_blind_repeat.png",cols=6)
json.dump(dict(where=[key(i) for i in q],blind=[key(i) for i in b],repeat=[key(i) for i in rep]),open("squeeze/eye_keys.json","w")); print(len(q),len(b),{g:len(x) for g,x in v.items()})
