from base import *
from bigguide import sample

if __name__=="__main__":
    A={"Pliny":pl(),"Celsus":P("celsus*.tess")+ISI(),"Columella":P("columella*.tess"),"Livy":P("exam/livy*.tess"),"Jerome":P("exam/jerome*.tess")}; B=old("Latin"); LT=lang("latin")
    mix=lambda h:[x for a,v in A.items() if a!=h for x in v]; med=lambda h:[x for a,v in LT.items() if a!=h for x in v]
    E,M="latin_herbarium_egerton747","latin_michael_scot_liber_introductorius"
    hid={"Latin gospels":gospel("Latin",21700),"Egerton herbal":cut(LT[E],21700),"Michael Scot":cut(LT[M],21700),"Livy":cut(A["Livy"],21700),"Columella":cut(A["Columella"],21700),"Jerome":cut(A["Jerome"],21700)}
    Q=[("Latin gospels","Bible 300k",sample(B,300000),1),("Latin gospels","mixed 300k",sample(mix(""),300000),1),("Egerton herbal","Bible 300k",sample(B,300000),1),("Egerton herbal","mixed 300k",sample(mix(""),300000),1),("Egerton herbal","medieval all",med(E),1),("Michael Scot","Bible 300k",sample(B,300000),1),("Michael Scot","mixed 300k",sample(mix(""),300000),1),("Michael Scot","medieval all",med(M),1)]
    Q+=[(h,"Bible 300k, 2nd draw+seed",sample(B,300000,2),2) for h in("Livy","Columella","Jerome")]
    with Pool(int(sys.argv[1])) as p:
        for h,gn,g,sd in Q:
            if (h,gn)==("Michael Scot","mixed 300k"): continue
            hs,K=disguise(hid[h],7); T=S(hs,130); G=S(g,220); R=full(T,G,p,seed=sd,islands=8,n0=40); gs=set(G.names); q=[K[w]==G.names[j] for w,j in list(zip(T.names,R[0][1]))[:100] if K[w] in gs]
            print(f"{h:15s} {gn:26s} {size(g):8,d} words: right {sum(q)} of {len(q)} = {100*np.mean(q):.0f}%",flush=True)
