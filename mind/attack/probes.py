import sys; sys.path.insert(0,"mind"); from lib import *
import torch.nn.functional as F
def fit(Z,t,tr,ok,cl):
    a=ok&tr; b=ok&~tr; mu,sd=Z[a].mean(0),Z[a].std(0)+1e-4; Q=np.c_[(Z-mu)/sd,np.ones(len(Z))]; Y=(t[:,None]==np.array(cl)).astype(np.float32); sw=(Y[a]/Y[a].mean(0)).sum(1); A=(Q[a]*sw[:,None]).T
    be=np.linalg.solve(A@Q[a]+10*np.eye(Q.shape[1]),A@Y[a]); p=np.array(cl)[(Q[b]@be).argmax(1)]; return p,t[b],b
bal=lambda p,t,cl:np.mean([(p[t==c]==c).mean() for c in cl])
def study(txt,name,fo,mod=None,quick=False):
    g,m=load(txt,name) if mod is None else mod; fd=g.folds(); te=[n for n in fd if fd[n]==fo]; X,W,M=windows(g,set(te)); wc=W.numpy(); PG=dict(g.PG)
    info={}
    for n,s,WW in g.P:
        if n in te: info[n]=[(0,0,0)]*2+[(min(wi,9),int(PG[n][li][1]),len(PG[n][li][0])) for li,wi,w_,a0,b0 in WW for q in range(a0,b0)]
    L=[];pg=[]
    for b,(n,a) in enumerate(M):
        for q in np.flatnonzero(wc[b]): L.append(info[n][a+q]); pg.append(n)
    L=np.array(L); sh=sorted({str(g.sheet(n)) for n in te}); tr=np.array([sh.index(str(g.sheet(n)))%2==0 for n in pg])
    def swap(d): 
        Y=X.clone()
        for a,b in d.items():
            if a in g.ix and b in g.ix: Y[Y==g.ix[a]]=g.ix[b]
        return Y
    pf={"p":"t","f":"k","P":"T","F":"K"} if txt=="zl" else {}
    var={"as is":X,"= hidden":swap({"=":"\n"})}
    if pf: var.update({"p f hidden":swap(pf),"both hidden":swap({**pf,"=":"\n"})})
    out={}
    def acts(m,Y):
        R=[]
        with torch.no_grad():
            for a in range(0,len(Y),12):
                r=run(g,m,Y[a:a+12,:-1].to(g.DEV))[1]; R.append([q[W[a:a+12].to(g.DEV)].float().cpu() for q in r[1:]])
        return [torch.cat([r[l] for r in R]).numpy() for l in range(g.LAY)]
    def probe(Zs,tag):
        for k,c,cl in(("first line",1,[0,1]),("word no",0,list(range(10)))):
            t=L[:,c]; ok=np.ones(len(t),bool); r=[fit(Z,t,tr,ok,cl) for Z in Zs]; out[tag,k]=[bal(p,q,cl) for p,q,_ in r]; p,q,b=r[1]
            out[tag,k+" plain"]=[(p==q).mean(),np.bincount(q).max()/len(q)]
            if k=="first line": w=L[b,0]>=4; out[tag,k+" word 5 on"]=[bal(p[w],q[w],cl)]
            else: out[tag,"word no by class"]=[(p[q==c]==c).mean() for c in cl]; out[tag,"word no mean miss"]=[np.mean([abs(p[q==c]-c).mean() for c in cl]),np.mean([abs(4.5-c) for c in cl])]
    for v,Y in var.items():
        if quick and v!="as is": continue
        probe(acts(m,Y),v)
    if not quick:
        for s in range(2): torch.manual_seed(s); u=g.GPT(0).to(g.DEV); u.eval(); probe(acts(u,X),f"untrained {s}")
        # plain rules, no AI: has a p/f sign been seen on this line; the mark that opened the line
        if pf:
            x=X[:,:-1].numpy(); S=[g.ix[c] for c in "pfPF" if c in g.ix]; N_=[g.ix[c] for c in "\n="]; h=[]
            for b in range(len(x)):
                f=0; z=[]
                for q in x[b]: f=0 if q in N_ else (1 if q in S else f); z.append(f)
                h.append(z)
            h=np.array(h)[wc]; t=L[:,1]; out["rule: p or f seen on this line","first line"]=[bal(h[~tr],t[~tr],[0,1])]
    return out
if __name__=="__main__":
    def show(t,R):
        print("==",t)
        for k in R[0]: print("  ",k,np.mean([r[k] for r in R],0).round(3))
    show("Jackdaw s1, 8 copies",[study("zl",f"f{k}_s1",k) for k in range(8)]); show("Jackdaw s8 (picture)",[study("zl",f"f{k}_s8",k) for k in (0,3)]); show("Monedula s8",[study("latin",f"latin_f{k}_s8",k) for k in (0,3)])
