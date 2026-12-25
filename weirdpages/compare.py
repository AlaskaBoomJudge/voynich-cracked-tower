"""Voynich against drift copies, copies with page character, and real books in the same page sizes."""
import json,glob,os; from core import *
P,_=load("ZL"); rng=np.random.default_rng(9); R=40; V0=Book(P); VP={m:final(V0.score(m,100,3))[2] for m in('whole','peers')}; N=len(P); names=[p[0] for p in P]; real=np.array([group(n) not in("3x","1x") for n in names]); out={}
def one(D,b,text):
    B=Book(D,names); o={m:B.score(m,R,b) for m in("whole","peers")}; F={m:final(o[m])[0] for m in o}; f={t:(tot(F["whole"],t)+tot(F["peers"],t))/2 for t in(True,False)}
    ex={k:float(np.median(o["peers"][k][:,0]-o["peers"][k][:,1])) for k in("spell","words","length")}
    for k in SCAL: x=o["peers"][k][:,0]-o["peers"][k][:,1]; ex[k]=float(np.std(x))
    fx={m:final(o[m],VP[m])[0] for m in o}; vp=tot(fx['peers'],True)[real]; vv=(tot(fx['whole'])+tot(fx['peers']))/2; print('    on the Voynich scale, peers text measures: median %.2f, 90%% point %.2f, top ten %.2f'%(np.median(vp),np.quantile(vp,.9),np.sort(vp)[-10:].mean()))
    return dict(ex=ex,vscale=vv.tolist(),vtext=vp.tolist(),**{("text" if t else "all"):f[t].tolist() for t in f},peers=tot(F["peers"]).tolist(),whole=tot(F["whole"]).tolist(),peers_text=tot(F["peers"],True).tolist())
import sys
def run(n,D,b): 
    out[n]=one(D,b,False); s=np.array(out[n]["peers_text"]); a=np.array(out[n]["text"]); t=np.sort(s[real])[::-1]
    print(n.ljust(42),"excess spell/words/len",*[round(out[n]["ex"][k],3) for k in("spell","words","length")],"| spread adj/rep/uniq",*[round(out[n]["ex"][k],3) for k in SCAL],"| top10 peers",t[:10].mean().round(2),"max",t[0].round(2),"n>2",(t>2).sum(),"| both rankings top10",np.sort(a[real])[-10:].mean().round(2),flush=True); json.dump(out,open("weirdpages/compare%s.json"%sys.argv[1],"w"))
if sys.argv[1]=="1":
    run("VOYNICH",P,0)
    for b in range(12): run("drift %d"%b,drift(P,rng),b)
if sys.argv[1]=="2":
    for b in range(4): run("page character %d"%b,drift(P,rng,donors=3),b)
    T=sum(len(l[0]) for _,x in P for l in x)
    rd=lambda f:re.findall(r"[^\W\d_]+",open(f,encoding="utf8",errors="replace").read().lower()); mix=[]
    for f in sorted(glob.glob("data/raw/medieval_books/*.txt")):
        w=rd(f) if "SOURCE" not in f else []; b=os.path.basename(f)[:-4]
        if len(w)>=T: run(b[:40],pour(P,w[:T]),1)
        elif b.startswith("italianmed") and len(w)>4000: mix+=w[:4500]
    if len(mix)>=T: run("Italian booklets, 4500 words each",pour(P,mix[:T]),1)
    for f in("latin_clean","german_clean","naibbe","selfcopy_1"):
        w=[join(x) for l in open(f"recut/texts/{f}.txt",encoding="utf8") for x in l.split()]; print(f,len(w))
        if len(w)>=T: run(f,pour(P,w[:T]),1)
