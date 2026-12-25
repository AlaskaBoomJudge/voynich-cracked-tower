from st_base import *
import time
if __name__=="__main__":
    for e in("ZL","IT"):
        v=vtext(e,"23"); print(e,len(v),v[0][0],v[0][1][:8]); 
        for nm,pg in(("star",STAR),("bath",BATH)):
            s=[x for x in v if x[0][1] in pg]; print(nm,len(s),len(pg),size(s))
    B=lang("latin"); print({k:size(v) for k,v in B.items()})
    for l in("castilian","italianmed"): print({k:size(v) for k,v in lang(l).items()})
    G=S([x for a,v in B.items() if "platearius" not in a for x in v],220); H,K=disguise(cut(B["latin_platearius_practica"],9907),7); 
    with Pool(4) as p:
        for isl,n0 in((8,40),(16,60)):
            t=time.time(); T=S(H,130); R=full(T,G,p,seed=1,islands=isl,n0=n0); print(isl,n0,time.time()-t); gs=set(G.names); q=[K[w]==G.names[j] for w,j in list(zip(T.names,R[0][1]))[:100] if K[w] in gs]; print(sum(q),len(q),agree(R)[:100].mean())
