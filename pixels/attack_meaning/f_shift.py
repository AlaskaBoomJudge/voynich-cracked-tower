from common import *
def moved(T,name):
    """page borders slid along the text: contents of the chunks turned round inside each section, page shapes stay"""
    C=chunks(T,c=Fe(T)); r=score([tuple(z) for z in C]); G={}
    for i,z in enumerate(C): G.setdefault(z[1],[]).append(i)
    o=[]
    for _ in range(1000):
        D=list(C)
        for v in G.values():
            k=R0.integers(0,len(v))
            for a,i in enumerate(v): j=v[(a+k)%len(v)]; D[i]=C[i][:5]+(C[j][5],C[j][6],C[j][7])
        o.append(score(D))
    o=np.array(o); print(f"{name:12s} real borders: S {1000*r[0]:.1f} D {1000*r[1]:.1f} S-D {1000*(r[0]-r[1]):.1f} cliff {r[2]:.2f} fade {r[3]:.2f} | slid borders: S-D median {1000*np.median(o[:,0]-o[:,1]):.1f} cliff median {np.median(o[:,2]):.2f}, 95% below {np.percentile(o[:,2],95):.2f}; share at or above real: S-D {(o[:,0]-o[:,1]>=r[0]-r[1]).mean():.3f} cliff {(o[:,2]>=r[2]).mean():.3f}; fade median {np.median(o[:,3]):.2f}",flush=True)
S=lambda h,i="":[p for p in P if meta[p[0]].get("H","") in tuple(h) and (not i or meta[p[0]]["I"]==i)]
moved(Q,"2+3"); moved(S("2"),"2"); moved(S("3"),"3"); moved(S("23","S"),"stars"); moved(S("23","B"),"bath"); moved(S("1"),"1")
w,st=book("latin_herbarium_egerton747"); moved(pour2(Q,w,st),"Latin ch/pg"); w,st=book("castilian_sevillana_medicina"); moved(pour2(Q,w,st),"Seville ch/pg"); moved(pour2(Q,w),"Seville run on")
print("run-on books, 25 starts each: cliff at or above 0.58 | and fade 0.42 to 0.78")
al=[]
for f in("latin_herbarium_egerton747","castilian_lilio_medicina_gordonio","castilian_sevillana_medicina","latin_trotula","italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento"):
    w,st=book(f)
    for nm,s in(("run on",None),("chapter per page",st)):
        r=np.array([cl(pour2(Q,w,s,int(len(w)*i/25))) for i in range(25)]); print(f"{f[:32]:34s}{nm:18s} cliff median {np.median(r[:,2]):.2f}, >=.58: {(r[:,2]>=.58).mean():.2f}, fade median {np.median(r[:,3]):.2f}, in .42-.78 {((r[:,3]>.42)&(r[:,3]<.78)).mean():.2f}, both cliff .35-.93 and fade {((r[:,3]>.42)&(r[:,3]<.78)&(r[:,2]>.35)&(r[:,2]<.93)).mean():.2f}, S {1000*np.median(r[:,0]):.1f}",flush=True)
