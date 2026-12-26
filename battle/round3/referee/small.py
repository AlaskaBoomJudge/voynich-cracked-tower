"""4. small counts: the author's own check, fit luck in B1, giveaways, first sign under first sign, near-copies, drift wheel seeds"""
import rlib,json,re,sys,os,subprocess,random,numpy as np; from rlib import RV,A; from collections import Counter
import importlib; H3=A.parent; B=H3.parent; MM=RV.MM
def drift():
    sys.path[:0]=[str(B/"round2"),str(B)]; import store,hashlib; S=json.load(open(B/"results.json",encoding="utf8"))["settings"]; store.init(S,{}); o={n:hashlib.md5(repr(store.normal(store.make1(store.OLD[n],"A1",9000))).encode()).hexdigest()[:8] for n in("drift","echo","big","stream")}; print("texts with hash seed",os.environ.get("PYTHONHASHSEED"),o)
if "drift" in sys.argv: drift(); sys.exit()
for h in ("1","2","1"): print(subprocess.run([sys.executable,"-W","ignore","-X","utf8","-B",__file__,"drift"],env={**os.environ,"PYTHONHASHSEED":h},capture_output=True,text=True,encoding="utf8",stdin=subprocess.DEVNULL).stdout.strip() or "failed",flush=True)
GEN=importlib.import_module("voynich_bench.generators"); PA=importlib.import_module("voynich_bench.parser"); GM=RV.GM; v=PA.parse_voynich_ivtff(RV.ROOT/"data/raw/zl/ZL3b-n.txt"); tg=GM.compute_all_metrics(v["words"],v["lines"])
S=[GM.score_against_voynich(GM.compute_all_metrics(*GEN.gen_chained_markov_grille(seed=s)),tg,GM.V2_TOLERANCES) for s in [42]+list(range(300,330))]; print("author's own set-up: seed 42",S[0]["passed_count"],"of 14, distance %.2f; 30 other seeds mean %.2f, all 14 in %.0f%%"%(S[0]["z_distance"],np.mean([s["passed_count"] for s in S[1:]]),100*np.mean([s["passed_count"]==14 for s in S[1:]])),flush=True)
F=json.load(open(H3/"fits.json")); bad={k:(t if t[0]=="abs" else ("abs",1.)) for k,t in GM.V2_TOLERANCES.items()}
for m in ("B1","B2","A1"):
    for nm,P in (("our refit",F[m+".grille"]["setting"]),("published",RV.published(m[0]))):
        for tn,tol in (("changed rule",bad),("author's rule",GM.V2_TOLERANCES)):
            X,t=rlib.dist(m,P,range(80000,80012),tol); e=[sum(x["tests"][k]["norm_distance"]**2 for k in("line_end_enrichment","line_start_enrichment"))/14/max(1e-9,x["z_distance"]**2) for x in X]; z=[x["z_distance"] for x in X]; print(m,nm,tn,"reported %.2f"%F[m+".grille"]["loss"],"| 12 new seeds median %.2f mean %.2f max %.1f | share of the two line-edge rules %.0f%% | passed %.1f"%(np.median(z),np.mean(z),max(z),100*np.mean(e),np.mean([x["passed_count"] for x in X])),"| real line end %.1f start %.1f"%(t["line_end_enrichment"],t["line_start_enrichment"]),flush=True)
# ---------- counts on texts; pages -> lines (paragraph start, words)
def texts(p):
    o=[]
    for l in open(p,encoding="utf8"):
        k,_,x=l.rstrip("\n").partition(" ")
        if k=="@text": o.append([])
        elif k=="@page":
            if not o: o.append([])
            o[-1].append([])
        elif k in("P","L"): o[-1][-1].append((k=="P",[RV.enc(w) for w in x.replace("."," ").split()]))
    return o
sys.path[:0]=[str(B/"round2"),str(B)]
import store; W=lambda t:[[(bool(a),[RV.enc("".join(w)) for w in l]) for a,l in p["lines"]] for b in t for p in b["pages"]]
SRC=dict(kestrel=RV.ROOT/"astra_llm/entries",line=H3/"texts",line3=H3/"texts",line2_pub=H3/"texts",grille=H3/"texts",grille_pub=H3/"texts",grille_fixed=A/"texts")
def near1(a,b):
    if a==b or abs(len(a)-len(b))>1: return a==b
    i=0
    while i<min(len(a),len(b)) and a[i]==b[i]: i+=1
    return a[i+1:]==b[i+1:] or a[i:]==b[i+1:] or a[i+1:]==b[i:]
def stats(X):
    c=Counter()
    for t in X:
        for p in t:
            for (s0,a),(s1,b) in zip(p,p[1:]):
                if not s1: c["nl"]+=1; c["same"]+=a[0][0]==b[0][0]
            w=[x for _,l in p for x in l]
            for x in w: c["w"]+=1; c["aiin"]+=x.endswith("aiin"); c["odd"]+=any(q in x for q in("oo","aa","ao","ay"))
            for s,l in p:
                if s: 
                    for x in l[1:]: c["pt"]+=1; c["pf"]+=x[0] in "pf"
                else: c["ls"]+=1; c["ydsq"]+=len(l[0])>1 and l[0][0] in "yds" and l[0][1] in "qyds" and l[0][:2]!="sh"
            for i in range(len(w)):
                for d in range(2,6):
                    if i+d<len(w): c["np"]+=1; c["near"]+=len(w[i])>1 and near1(w[i],w[i+d])
    q=lambda a,b:100*c[a]/max(1,c[b]); return [q("same","nl"),q("near","np"),q("aiin","w"),q("odd","w"),q("pf","pt"),q("ydsq","ls")]
print("\n% first sign same as line above | near-copies 2 to 5 words on | words ending aiin | words with oo aa ao ay | later words of top lines starting p or f | other lines starting y d s + q y d s")
for m in MM:
    print(m,"real",np.round(stats([W(store.halves(*store.ROUNDS[m])[1])]),1).tolist())
    for i,d in SRC.items(): X=texts(d/f"{'line2' if i=='line' else i}.{m}.txt"); print(m,i,len(X),np.round(stats(X[:12]),1).tolist(),flush=True)
