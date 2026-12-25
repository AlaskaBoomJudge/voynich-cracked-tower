"""Double/single ratio of every letter in every text on disk; then how guessable the next sign is with ii, iin, ee joined."""
import importlib.util as u,os,glob
s=u.spec_from_file_location("units_runs",os.path.join(os.path.dirname(os.path.abspath(__file__)),"runs.py")); R=u.module_from_spec(s); s.loader.exec_module(R)
from units import *
allr=[]; nt=0
for p in sorted(glob.glob(os.path.join(controls.D,"*"))):
    f=os.path.basename(p)
    if not os.path.isfile(p) or not f.endswith((".txt",".tess")) or any(k in f.lower() for k in("naibbe","selfcit","voynich.txt","zl","ivtff","eva","null","shuffle")): continue
    try: W=controls.words(f)[:20000]
    except Exception as e: print("skip",f,e); continue
    if len(W)<3000: continue
    nt+=1; r=sorted(((c[2]/max(1,c[1]),x,sum(c.values())) for x,c in R.runs(W).items() if sum(c.values())>=100),reverse=True); allr+=[(a,x,f) for a,x,_ in r]
    print(f"{f[-60:]:60s} {len(W):6d}",[(x,round(a,2),n) for a,x,n in r[:3]])
print("texts",nt,"letters",len(allr),"above 1:",[(x,round(a,2),f[-40:]) for a,x,f in allr if a>1],"above .35:",sum(a>.35 for a,_,_ in allr))
def h2(S):
    C=collections.Counter(); P=collections.Counter()
    for s in S:
        s=("^",)+tuple(s)+("$",)
        for a,b in zip(s,s[1:]): C[a,b]+=1; P[a]+=1
    n=sum(C.values()); return -sum(k*math.log2(k/P[a]) for (a,_),k in C.items())/n
def tok(w,U):
    out=[];i=0
    while i<len(w):
        m=next((x for x in U if w.startswith(x,i)),w[i]); out.append(m); i+=len(m)
    return out
B=["cth","ckh","cph","cfh","ch","sh"]
for h in "123":
    W=list(R.vlines("data/raw/zl/ZL3b-n.txt",h)); print("scribe",h,"uncertainty of the next sign, bits:",{n:round(h2([tok(w,B+U) for w in W]),2) for n,U in(("split",[]),("ii joined",["iii","ii"]),("iin,in joined",["iiin","iin","in"]),("aiin,ain joined",["aiiin","aiin","ain","iin","in"]),("plus ee",["aiiin","aiin","ain","iin","in","eee","ee"]))})
for n in R.known.F: 
    W=R.known.txt(n); print(n,round(h2(W),2)) if W else None
