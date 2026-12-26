"""1. grille refitted with the author's real rules -> fits_fixed.json, texts/grille_fixed.*, texts/grille_careful.* (careful: best of the top ten over 6 new seeds)"""
import rlib,json,numpy as np; from rlib import RV,A; from concurrent.futures import ProcessPoolExecutor
def job(m):
    _,_,o=rlib.fit(m); T=RV.GM.V2_TOLERANCES; top=o.pop("top"); av=[float(np.mean([x["z_distance"] for x in rlib.dist(m,P,range(70000,70006),T)[0]])) for P in top]; c=top[int(np.argmin(av))]
    lay=RV.read(RV.B/f"give/{m}.layout.txt"); (A/"texts").mkdir(exist_ok=True)
    for n,P in (("grille_fixed",o["setting"]),("grille_careful",c)): RV.dump(A/f"texts/{n}.{m}.txt",[RV.run_g(P,lay,5000+k) for k in range(40)],lay,f"{n}, match {m}")
    return m,o,c,av
if __name__=="__main__":
    F={}
    with ProcessPoolExecutor(4) as p:
        for m,o,c,av in p.map(job,RV.MM): F[m]=dict(fixed=o,careful=c,top10_on_new_seeds=av); print(m,"loss %.2f published %.2f | top ten on new seeds"%(o["loss"],o["published_rates_loss"]),np.round(av,2),{k:round(v,3) for k,v in o["setting"].items() if not isinstance(v,list)},o["seconds"],"s",flush=True)
    json.dump(F,open(A/"fits_fixed.json","w"),indent=1)
