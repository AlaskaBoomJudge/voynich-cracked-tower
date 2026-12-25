"""fixed text whose overflowing last word is abbreviated when at least part*width fits; by text, all scored like the Voynich, incl. sheet range and broken-word excess"""
import re
code=open("a3.py",encoding="utf8").read(); code=code[:code.index("T=score.table(o,med); print")]; exec(code)
def pp(part): return code.replace("room<.35*y","room<%s*y"%part)
for part in(.15,.35,.5):
    ns={}; exec(pp(part),ns)
    for nm in("selfcopy","seam","latin","italian"):
        z=[]
        for i in range(12):
            pg=ns["pour"](ns["stream"](nm,inf["nat"],med,ns["r"]),"shorten"); T=score.table(pg,med); f=score.full(T,[x["sheet"] for x in pg],199,i); ab=np.mean([d["words"][-1].endswith("@") for x in pg for d in x["lines"] if not d["draw"]]); z.append((f["r"],f["p"]<=.01,T[:,2].std()*med,T[:,3].std()*med,ab))
        z=np.array(z); print("part",part,nm,"r %.3f (%.3f to %.3f) found %.0f/12, below Voynich top 0.069: %d/12 | sd P %.1f N %.1f | last words shortened %.0f%%"%(z[:,0].mean(),z[:,0].min(),z[:,0].max(),z[:,1].sum(),(z[:,0]<.069).sum(),z[:,2].mean(),z[:,3].mean(),100*z[:,4].mean()),flush=True)
