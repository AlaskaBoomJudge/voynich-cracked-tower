from hmm import *
import time
R=pickle.load(open("squeeze/strips.pkl","rb")); rng=np.random.default_rng(3)
def teach(R,N=14000,it=12,show=True):
    ex=[]
    for r in R:
        if len(r["bw"])!=len(r["W"]): continue
        for (w,raw,a,b),t,x0,x1 in zip(r["W"],r["bw"],r["bx"],r["bx2"]):
            if un(w)!=t or not re.fullmatch("[a-zA-Z]+",w) or any(c not in NS for c in w): continue
            a0=int(max(0,x0-5)); a1=int(x1+5); ex.append((r["G"][:,a0:a1],w))
    ex=[ex[i] for i in rng.permutation(len(ex))[:N]]; data=[];ws=[]
    for g,w in ex:
        X=feat(g)
        if len(X)<sum(NS[c] for c in w)+2: continue
        data.append(X);ws.append(w)
    m=M(sorted(NS)); P=[flat(m,X,w) for X,w in zip(data,ws)]; m.fitstats(data,P)
    for i in range(it):
        t=time.time(); o=[m.vit(X,w) for X,w in zip(data,ws)]; m.fitstats(data,[a[0] for a in o])
        if show: print(i,len(data),"score a column %.3f"%(sum(a[2] for a in o)/sum(map(len,data))),round(time.time()-t),"s",flush=True)
    return m
if __name__=="__main__":
    m=teach(R); pickle.dump(m,open("squeeze/model.pkl","wb")); print({c:int(m.n[m.off[c]]) for c in m.off})
