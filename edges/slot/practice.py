import sys
from multiprocessing import Pool
from fakes import *
TEN="corema_b4 corema_gr1 corema_ka1 corema_w1 corema_w4 corema_wo4 apicius frati colori galante".split(); EXTRA="egerton_herbs trotula linnaeus small_pooled".split()
STAT="one"
def job(a):
    kind,name,i=a; voy=True
    if kind=="none":
        if name=="chain": E=chain(i)
        elif name=="prose":
            voy=False; w=[x for x in re.findall(r"[^\W_]+",open(R+"data/raw/medieval_books/"+["latin_bacon_secretum_secretorum","castilian_sevillana_medicina","castilian_lilio_medicina_gordonio","italianmed_spezi_due_trattati_uccelli"][i%4]+".txt",encoding="utf8").read().lower())]; E=pour(w,3000+9000*(i//4))
        else: E=pour(tokens("recut/texts/"+name+".txt"),(i*5000))
    elif kind.startswith("plant"):
        q,b=map(float,kind[5:].split("_")); E=plant(chain(100+i) if i%2 else pour(tokens(f"recut/texts/seam_ZL_23_{i%8+1}.txt")),q,b,i)
    else:
        X=BOOKS[name]() if name!="small_pooled" else sum([BOOKS["corema_"+m]() for m in "b1 h3 h4 m10 sb3 br1".split()],[]); voy=False
        if kind!="plain": X=disguise(X,kind,i)
        E=lay(X)
    r=run(E,voy,K=400,seed=i,stat=STAT); return a,r
if __name__=="__main__":
    which=sys.argv[1]; STAT=sys.argv[2] if len(sys.argv)>2 else "one"
    J={"none":[("none",f"seam_ZL_23_{k}",0) for k in range(1,9)]+[("none","selfcopy_1",0),("none","selfcopy_2",0),("none","selfcopy_1",1),("none","naibbe",0),("none","naibbe",1)]+[("none","chain",i) for i in range(20)]+[("none","prose",i) for i in range(8)],
       "plant":[(f"plant{q}_{b}","",i) for q,b in((.8,.2),(.6,.2),(.8,.5),(.5,.2)) for i in range(10)],
       "plain":[("plain",t,0) for t in TEN+EXTRA],"A":[("A",t,i) for t in TEN+EXTRA for i in(0,)],"B":[("B",t,i) for t in TEN+EXTRA for i in(0,)]}[which]
    G={}
    with Pool(2,initializer=lambda s:globals().__setitem__("STAT",s),initargs=(STAT,)) if False else Pool(2) as P:
        for a,r in P.imap(job,J):
            G.setdefault(a[0],[]).append(r["p"]<.05); print(a,"n",r["n"],"words",r["words"],"fam",r["nf"],"score %.2f z %.2f p %.3f"%(r["score"],r["z"],r["p"]),r["chosen"][:2],r["top"][:3],flush=True)
    for k,v in G.items(): print("==",k,"found",sum(v),"of",len(v))
