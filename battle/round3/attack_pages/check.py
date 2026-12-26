"""check.py : how far the control misses, and which single matches a newcomer wins"""
import contextlib,io,sys
sys.argv=["tables.py"]
with contextlib.redirect_stdout(io.StringIO()): exec(open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.abspath(__file__)),"tables.py"),encoding="utf8").read().split("json.dump(")[0].replace("N=2000","N=2"))
f=lambda a,x:float(tot(P[a,x[0],x[1]].mean(0))); h=lambda a,x:float(np.mean(D[a,x[0],x[1]]))
for i in NEW_:
    print(i,"beats on 34 tests:",[(x,o,round(f(i,x),1),round(f(o,x),1)) for x in ALLM for o in OLD_[:2] if f(i,x)>f(o,x)],"detective:",[(x,o,round(h(i,x),1),round(h(o,x),1)) for x in ALLM for o in OLD_[:2] if h(i,x)<h(o,x)])
for v in VS:
    Q=pickle.load(open(PG/f"w/{v}/score.pkl","rb")); n=pickle.load(open(MY/f"s/{v}.pkl","rb"))
    for r in RS_[v]:
        for a,b in zip(n["M"]["kestrel",r],Q["M"]["kestrel",r]):
            for k in ALL:
                if a[k]==a[k] and abs(a[k]-b[k])>1e-6*max(1,abs(b[k])): print("control differs",v,r,k,a[k],b[k],"error width",Q["R"][r][k][1])
