"""E: claim 7 with comparable variables. F: word families."""
from a5 import *
import jftexts as J
from multiprocessing import Pool
V0=rd("texts4/Voynich_ZL_23~0~0.txt")
def lagx(L,FM=None,F="V",mode="exact",ks=(1,2,3,4,5,6)):
    T=Tx(L,F,near=False)
    if FM is not None: T.F=np.stack([np.unique([str(f(w)) for w in T.ty],return_inverse=True)[1] for f in FM])
    g=T.strata(mode); I=np.arange(T.n); o=[]; pg=I//400
    for k in ks: a=I[:-k][T.ln[:-k]==T.ln[k:]]; o.append(ci(pairex(T,g,a,a+k),pg[a])[:2])
    return o
def rnd(L,seed):
    """six letter variables made like the Voynich's, letters picked at random with matching commonness: two 'which of these letters first' (6 and 2 letters), two counts, one 'has', last letter"""
    r=random.Random(seed); c=collections.Counter("".join(w for x in L for w in x)); al=[x for x,_ in c.most_common(20)]; r.shuffle(al); A,B,e,i,d=al[:5],al[5:7],al[7],al[8],al[9]
    return [lambda w:next((x for x in w if x in A),"-"),lambda w:next((x for x in w if x in B),"-"),lambda w:min(3,w.count(e)),lambda w:min(3,w.count(i)),lambda w:d in w,lambda w:w[-1]]
fm=lambda o:" ".join(f"{m:5.2f}±{s:.2f}" for m,s in o)
def book(n):
    L=J.T4(J.F[n]); w=J.fl(L)[:21700]; i=list(J.F).index(n); s=f"{n}\n   letters: their six variables, own lines   {fm(lagx(L,F='R'))}\n   letters: Voynich-like shape variables     {fm(lagx(L,F='B'))}\n"
    R=np.array([[m for m,_ in lagx(L,rnd(L,100+q))] for q in range(12)]); s+=f"   letters: 12 random letter sets, median    "+" ".join(f"{x:5.2f}     " for x in np.median(R,0))+f"  share of sets with next-door likeness below luck {(R[:,0]<0).mean():.2f}, 2-3 apart below {(R[:,1:3].mean(1)<0).mean():.2f}, highest 1-3 mean {R[:,:3].mean(1).max():.2f}\n"
    D=[lagx(J.strict(w,V0,10+i+50*q)) for q in range(3)]; s+=f"   dressed one-to-one, Voynich variables     {fm([(np.mean([d[k][0] for d in D]),np.mean([d[k][1] for d in D])) for k in range(6)])}\n   dressed three twins, Voynich variables    {fm(lagx(J.twins(w,V0,20+i,(1,1,1))[0]))}\n   dressed seven forms, Voynich variables    {fm(lagx(J.habit(w,7,3,7000+i)))}\n"
    return s
def fam(a):
    n,L=a; T=Tx(L); c=np.bincount(T.t); top=np.argsort(-c)[:30]; qo=np.array([w[:2]=="qo" for w in T.ty]); rt=np.zeros(len(T.ty),bool); rt[top]=True
    ne=np.zeros(len(T.ty),bool)
    for z in("qokedy","qokeedy","Cedy","daiin","okaiin"): 
        if z in T.ty: ne|=T.N[list(T.ty).index(z)]
    s=n+"\n"
    for nm,bad in(("all words",np.zeros(len(T.ty),bool)),("without qo- words",qo),("without the 30 commonest",rt),("without anything within 2 changes of qokedy qokeedy Cedy daiin okaiin",ne),("only words used 10 times or less",c>10)):
        P=inline(T,(1,2,3))
        def st(T,t,a,b): k=~(bad[t[a]]|bad[t[b]]); o=pairstats(T,t,a[k],b[k]); return {q:o[q] for q in("m","m_far2","far")}
        o=excess(T,P,"250",40,stats=st); k=~bad[T.t]; s+=f"   {nm:72s} share of words {k.mean():.2f} | likeness 1,2,3 apart "+" ".join(f"{o[q,'m'][0]:5.2f}({o[q,'m'][1]:3.0f})" for q in(1,2,3))+" | otherwise-different "+" ".join(f"{o[q,'far'][0]:5.2f}({o[q,'far'][1]:3.0f})" for q in(1,2,3))+"\n"
    # inside the same line only
    o=excess(T,{k:(a[(T.pos[a]==1)&(T.pos[b]==1)],b[(T.pos[a]==1)&(T.pos[b]==1)]) for k,(a,b) in inline(T,(1,2,3,4,5)).items()},"line",40); s+="   luck = same line in random order: all pairs "+" ".join(f"{o[q,'m'][0]:5.2f}({o[q,'m'][1]:3.0f})" for q in(1,2,3,4,5))+" | otherwise-different "+" ".join(f"{o[q,'far'][0]:5.2f}({o[q,'far'][1]:3.0f})" for q in(1,2,3,4,5))+"\n"
    return s
if __name__=="__main__":
    with Pool(5) as p:
        print("VOYNICH, exact-place luck, lags 1-6:",fm(lagx(V0)),"| IT",fm(lagx(rd("texts4/Voynich_IT_23~0~0.txt"))))
        for s in p.imap(book,list(J.F)): print(s,flush=True)
        for s in p.imap(fam,[(f"VOYNICH {h} {e}",rd(f"texts4/Voynich_{e}_{h}~0~0.txt")) for h in("23","1") for e in("ZL","IT")]+[(f,pickle.load(open(HERE+f+".pkl","rb"))) for f in("f_ZL_process_1","f_ZL_memory_1","f4_ZL_records_1.5_1","f_ZL_line_word_1","f4_ZL_join__1","f_ZL_none_+near_repeats_1")]): print(s,flush=True)
