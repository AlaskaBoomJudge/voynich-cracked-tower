from prof import *
os.makedirs("s",exist_ok=True) if 0 else os.makedirs(W+"/s",exist_ok=True)
def put(n,L): open(f"{W}/s/{n}.txt","w",encoding="utf-8",newline="\n").write("\n".join(" ".join(x) for x in L if x))
r=random.Random(77)
def loose(w): return "".join((lambda c:c*(1+(c in "ei" and r.random()<.35)))(r.choice("kt") if c in "kt" else r.choice("CS") if c in "CS" else r.choice("ao") if c in "ao" else c) for c in w)
for n in("german137","torrella"): L=strict(src(n),V,4000); put("dressed_"+n,L); put("loosened_"+n,[[loose(w) for w in x] for x in L])
put("twins3even_egerton",twins(src("egerton"),V,2001,[1,1,1])[0])
T=["s/loosened_german137","s/loosened_torrella","s/twins3even_egerton","s/dressed_german137"]
A=P+"texts/"; Q=[W+"/"+x+".txt" for x in T[:3]]+[A+x+".txt" for x in ["voynich_ZL_1","voynich_IT_1"]+[f"seam_{e}_1_{k}" for k in(1,2,3,4) for e in("ZL","IT")]+["seam_IT_23_3","seam_IT_23_4"]+[f"seam_ZL_23_{k}" for k in(4,5,6,7,8)]]
f=open(W+"/j6.txt","w"); subprocess.run([W+"/recut_m.exe","3","4"]+Q,stdout=f)
