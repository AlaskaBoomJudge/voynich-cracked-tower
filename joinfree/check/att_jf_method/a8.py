"""paragraph ends: which feature makes them unlike; how far likeness reaches; significance of lag 2 against neighbours; line-end claim with their own recipe but true line ends only"""
from a5 import *
for e in("ZL","IT"):
    L=rd(f"texts4/Voynich_{e}_23~0~0.txt"); T=Tx(L,near=False); M=meta(e,"23",T.n); g=T.strata("exact"); I=np.arange(T.n); pg=M["pg"]
    # paragraph-first lines get their own stratum
    firstline=np.zeros(T.n,bool); fl={}
    for i in range(T.n): fl.setdefault(M["pa"][i],M["li"][i])
    firstline=np.array([fl[M["pa"][i]]==M["li"][i] for i in range(T.n)]); g2=g*2+firstline
    for nm,G in(("their luck",g),("luck keeps first lines of paragraphs apart",g2)):
        r={}
        for w,q in(("inside",lambda a,b:T.ln[a]==T.ln[b]),("over, all their line ends",lambda a,b:T.ln[b]-T.ln[a]==1),("over, same paragraph",lambda a,b:(M["li"][b]-M["li"][a]==1)&(M["pa"][a]==M["pa"][b])),("over paragraph end, same page",lambda a,b:(M["li"][b]-M["li"][a]==1)&(M["pa"][a]!=M["pa"][b])&(pg[a]==pg[b]))):
            ms=[]
            for k in(2,3,4): a=I[:-k]; b=a+k; s=q(a,b); ms.append(ci(pairex(T,G,a[s],b[s]),pg[a[s]]))
            r[w]=(np.nanmean([x[0] for x in ms]),np.nanmean([x[2] for x in ms],0))
        x=r["over, same paragraph"][1]/r["inside"][1]; y=r["over, all their line ends"][1]/r["inside"][1]
        print(e,nm,"|"," | ".join(f"{k} {v[0]:.2f}±{v[1].std():.2f}" for k,v in r.items()),f"| kept: all their ends {r['over, all their line ends'][0]/r['inside'][0]:.2f} ({np.percentile(y,5):.2f}-{np.percentile(y,95):.2f}), same paragraph {r['over, same paragraph'][0]/r['inside'][0]:.2f} ({np.percentile(x,5):.2f}-{np.percentile(x,95):.2f})")
def far(n,L):
    T=Tx(L,near=False); g=T.strata("1000"); I=np.arange(T.n); o=[]
    for lo,hi in((1,1),(2,2),(3,5),(6,10),(11,20),(21,40),(41,80),(81,160),(161,320)):
        o.append(np.mean([np.nanmean(pairex(T,g,I[:-k],I[:-k]+k)) for k in range(lo,hi+1,max(1,(hi-lo)//12))]))
    print(f"{n:24s} luck in 1,000-word stretches, lines ignored; distance 1,2,3-5,6-10,11-20,21-40,41-80,81-160,161-320: "+" ".join(f"{x:5.2f}" for x in o))
for h in("23","1"):
    for e in("ZL","IT"): far(f"VOYNICH {h} {e}",rd(f"texts4/Voynich_{e}_{h}~0~0.txt"))
for f in("f_ZL_process_1","f_ZL_process_2","f_ZL_memory_1","f_ZL_memory_2","f_ZL_line_word_1","f4_ZL_records_1.5_1","f4_ZL_join__1"): far(f,pickle.load(open(HERE+f+".pkl","rb")))
