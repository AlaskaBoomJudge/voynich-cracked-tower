"""pseudo-books drawn from the first-order model (x1.3, matching real neighbour info), refitted the same way"""
import sys,crf_fast; sys.modules["crf"]=crf_fast; from ev import *; from ev import _ids; import multiprocessing as mp, pickle, time, sys
import run1
def pseudo(rep):
    D=pickle.load(open("d1.pkl","rb"))["ZL crossfit lam25 x1.3"]; S=stretches(); 
    # model groups lose the stretch object; rebuild by walking the same prep order
    out=[]; it=iter(D)
    for k in range(5):
        te=[s for s in S if s.leaf%5==k]; G=collections.defaultdict(list)
        for s in te:
            n=len(s.w); kk=math.ceil(n/12); cuts=[round(i*n/kk) for i in range(kk+1)]
            for a,b in zip(cuts,cuts[1:]):
                if b-a>=2: G[b-a].append((s,a,b))
        new={id(s):s.w[:] for s in te}
        for n,L in sorted(G.items()):
            bs=400 if n<=8 else 150 if n<=10 else 60
            for z in range(0,len(L),bs):
                w,p,per=next(it)
                for q,(s,a,b) in enumerate(L[z:z+bs]): assert s.w[a:b]==w[q]; new[id(s)][a:b]=[w[q][i] for i in per[q,rep]]
        for s in te: t=St(); t.__dict__.update(s.__dict__); t.w=new[id(s)]; out.append(t)
    return out
def f(a):
    rep,k=a; S=pseudo(rep); tr=[s for s in S if s.leaf%5!=k]; te=[s for s in S if s.leaf%5==k]; m=Model(tr,8); th=fit(m,m.groups,25,80); ge=m.prep(te,12); rng=np.random.default_rng(k)
    return rep,{s:[(g.words,[x.page for x,_,_ in g.src],sample(m,g,th,40,rng,s)) for g in ge] for s in (1.,1.3)}
if __name__=="__main__":
    P=mp.Pool(int(sys.argv[1])); acc={}
    for rep,r in P.imap(f,[(rep,k) for rep in range(int(sys.argv[2]),int(sys.argv[3])) for k in range(5)]):
        acc.setdefault(rep,[]).append(r)
        if len(acc[rep])==5:
            for s in (1.,1.3):
                parts=[g for x in acc[rep] for g in x[s]]; o,re_,Br,B,sm=report("",parts,200,True); i=[mi(parts,A,Bb,1) for A,Bb in (("right","left"),("fl","fl"))]; print(rep,s,"pseudo-real",np.round(o[:,0],2),"model",np.round(o[:,1],2),"residual",np.round(re_,2),"info",np.round(i,3),"model info",round(mi(parts,"right","left",1,0),3),round(mi(parts,"fl","fl",1,0),3),flush=True)
            acc[rep]=None; _ids.clear()
