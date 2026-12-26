"""write.py : newcomers' texts for the eight set-ups. rivals.py is used unedited; only the files it reads and the number of tries differ. -> texts/<VAR>.<id>.<match>.txt, fits.json"""
import sys,json,time; from pathlib import Path; from concurrent.futures import ProcessPoolExecutor,as_completed
sys.dont_write_bytecode=True; ME=Path(__file__).resolve().parent; sys.path.insert(0,str(ME.parent))
import rivals as R, random, numpy as np
PG=ME.parents[1]/"round2/kestrel_attack/pages/w"; VARS=["deal1","deal2","deal3","deal4","deal5","it","s2","s2p"]; N=12
ms=lambda v:["B1","B2"] if v[0]=="s" else list(R.MM)
F0=json.load(open(ME.parent/"fits.json"))
if sys.platform=="win32":
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.c_void_p(-1),0x4000)
READ=R.read; MAK0=dict(R.MAK)
def rd(v,m,k): return READ(PG/v/f"give/{m}.{k}.txt")
def save(v,i,m,X,lay): (ME/"texts").mkdir(exist_ok=True); R.dump(ME/f"texts/{v}.{i}.{m}.txt",X,lay,f"{i}, set-up {v}, match {m}")
def go(a):
    v,m,i=a; t0=time.time(); pg=rd(v,m,"learn"); lay=rd(v,m,"layout"); assert not {p.name for p in pg}&{p.name for p in lay}
    R.read=lambda p:pg; o={}
    if i[:4]=="line":
        k=int(i[4]); mod,dr,nr,_,_=MAK0[k]
        if i.endswith("_pub"): s=json.load(open(R.LM/f"results/line{k}_fit_B.json"))["best"]["setting"]
        elif i.endswith("_bat"): s=F0[f"{m}.{k}"]["setting"]
        else: R.MAK[k]=(mod,dr,nr,90,60); o=R.fit_line((m,k))[2]; s=o["setting"]
        L=mod.learn(pg); sh=[[(l.starts_paragraph,len(l.words)) for l in p.lines] for p in lay]; X=[mod.make(s,L,sh,seed=5000+n) for n in range(N)]
    else:
        if i=="grille_pub": P=R.published(m[0])
        else: o=R.fit_g(m,150)[2]; P=o["setting"]
        X=[R.run_g(P,lay,5000+n) for n in range(N)]
    save(v,i,m,X,lay); return a,o,round(time.time()-t0)
if __name__=="__main__":
    I=sys.argv[1].split(","); J=[(v,m,i) for i in I for v in (sys.argv[3].split(",") if len(sys.argv)>3 else VARS) for m in ms(v) if not (ME/f"texts/{v}.{i}.{m}.txt").exists()]; f=ME/"fits.json"; F=json.load(open(f)) if f.exists() else {}
    with ProcessPoolExecutor(int(sys.argv[2])) as p:
        for q in as_completed([p.submit(go,j) for j in J]):
            a,o,s=q.result(); print(*a,s,"s","loss %.2f"%o["loss"] if o else "",flush=True)
            if o: F[".".join(a)]=o; json.dump(F,open(f,"w"),indent=1)
