"""Copy test with controls. A judged passage q (n words) follows: nothing / other words of the page / the same words shuffled / the same words. Optional filler words between."""
import sys; sys.path.insert(0,"mind"); from lib import *; import torch.nn.functional as F
def test(g,m,te,n=30,gap=0,per=3,seed=2):
    r=np.random.default_rng(seed); out=[]; late=[]; T=g.CTX
    for nm,s,WW in g.P:
        if nm not in te or len(WW)<2*n+gap: continue
        k=len(WW)
        for _ in range(per):
            a=int(r.integers(0,k-n+1)); left=[b for b in range(0,k-n-gap+1) if b+n+gap<=a or b>=a+n]
            if not left: continue
            b=int(r.choice(left)); sg=lambda u,v:[g.ix[c] for w in WW[u:v] for c in s[w[3]:w[4]]]; q=sg(a,a+n); o=sg(b,b+n); f=sg(b+n,b+n+gap); pe=r.permutation(n); sq=[c for i in pe for c in sg(a+i,a+i+1)]
            if 2+max(len(o),len(q))+len(f)+len(q)>T: continue
            row=[]
            for p in ([],o,sq,q):
                z=torch.tensor([[0,3]+p+(f if p else [])+q],device=g.DEV)
                with torch.no_grad(): lp=F.log_softmax(run(g,m,z[:,:-1])[0].float(),-1)[0]
                l=(-lp.gather(1,z[0,1:,None])[-len(q):,0]/math.log(2)).cpu().numpy(); row.append(l)
            out.append([l[1:].mean() for l in row]); late.append([l[len(l)//2:].mean() for l in row])
    return np.array(out),np.array(late)
def show(t,O):
    o=np.concatenate([a for a,_ in O]); l=np.concatenate([a for _,a in O]); d=o[:,1]-o[:,3]; e=1.96*d.std()/np.sqrt(len(d)); print(f"{t:34s} n {len(o):4d} | nothing {o[:,0].mean():.2f} other {o[:,1].mean():.2f} shuffled {o[:,2].mean():.2f} same {o[:,3].mean():.2f} | same easier by {d.mean():.3f} +-{e:.3f} bits = {100*d.mean()/o[:,1].mean():.1f}% ; second half of passage {100*(1-l[:,3].mean()/l[:,1].mean()):.1f}%",flush=True)
if __name__=="__main__":
    def L(t,n,k): g,m=load(t,n); fd=g.folds(); return g,m,{a for a in fd if fd[a]==k}
    Z=[L("zl",f"f{k}_s1",k) for k in range(8)]
    # each load reloads gpt2, so keep each g with its own model
    for n,gap in((5,0),(10,0),(20,0),(30,0),(10,10),(10,20),(10,40),(20,20)): show(f"Jackdaw: {n} words, {gap} between",[test(*z,n=n,gap=gap) for z in Z])
    A=[L("latin",f"latin_f{k}_s8",k) for k in(0,3)]
    for n,gap in((10,0),(30,0),(10,20)): show(f"Monedula: {n} words, {gap} between",[test(*z,n=n,gap=gap,per=8) for z in A])
    os.environ["HH"]="8"; A=[L("latin",f"latin_f{k}_s9",k) for k in(0,3)]
    for n,gap in((10,0),(30,0),(10,20)): show(f"Latin, 4M numbers: {n} words, {gap}",[test(*z,n=n,gap=gap,per=8) for z in A])
