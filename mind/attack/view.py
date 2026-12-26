"""Train the same small model with a short view from the start. view.py TXT VIEW FOLD SEED [kind]"""
import sys,os,json,math,time
txt,view,fo,seed=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); KIND="kind" in sys.argv
os.environ.update(TXT=txt if txt in("zl","latin") else "../mind/attack/"+txt,D="80",LAY="3",HEADS="4",DROP="0.1",WD="0.1",CTX="384",STEPS="5000")
sys.path.insert(0,"tinyai"); import gpt2 as g,torch,torch.nn.functional as F,numpy as np
torch.set_num_threads(2); N=len(g.V); DEV=g.DEV
SEP=torch.tensor([v in(" ","\n","=") or v[0]=="<" for v in g.V],device=DEV); NL=torch.tensor([v in("\n","=") or v[0]=="<" for v in g.V],device=DEV)
ks=sorted({str((m.get("L"),m.get("H"),m.get("I"))) for m in g.meta.values()}); kd={n:ks.index(str((m.get("L"),m.get("H"),m.get("I")))) for n,m in g.meta.items()}
def fwd(s,x):
    # with kind: page kind number is packed above the sign number
    k=x//N; x=x%N; B,T=x.shape; i=torch.arange(T,device=DEV); d=(i[None]-i[:,None]).float(); sl=2.0**(-8*torch.arange(1,5,device=DEV)/4); mask=(d[None]*sl[:,None,None]).masked_fill(d[None]>0,-1e9)[None]
    if view!="all":
        if view=="itself": ok=(i[None]==i[:,None])[None]
        else: S=SEP if view=="word" else NL; b=torch.cummax(torch.where(S[x],i[None].expand(B,T),0),1)[0]; ok=i[None,None]>=b[:,:,None]
        mask=mask.masked_fill(~ok[:,None],-1e9)
    h=s.e(x)
    if KIND: h=h+s.pos(k+300)
    h=s.d(h)
    for b in s.b: h=b(h,mask)
    return F.linear(s.n(h),s.e.weight)
g.GPT.forward=fwd; f=g.folds()
def seq(n,s): return g.seq(n,s,False)+(N*kd[n] if KIND else 0)
_l=g.F.cross_entropy
if KIND:
    b0=g.batch
    def batch(X,r): x,y=b0(X,r); return x,torch.where(y>=0,y%N,y)
    g.batch=batch
    def rate(m,x,step=128):
        m.eval(); n=len(x)-1; r=np.zeros(n); a=0
        with torch.no_grad():
            while a<n:
                b=min(n,a+(384 if a==0 else step)); st=max(0,b-384); lp=F.log_softmax(m(torch.tensor(x[st:b],device=DEV)[None])[0].float(),-1).cpu(); t=torch.tensor(x[st+1:b+1]%N); q=-lp[torch.arange(len(t)),t].numpy()/math.log(2); r[a:b]=q[a-st:]; a=b
        return r
    g.rate=rate
if __name__=="__main__":
    t=f"{txt}_{view}{'_kind' if KIND else ''}_f{fo}_s{seed}"; out=f"mind/attack/m/{t}"
    if os.path.exists(out+".npz"): sys.exit()
    X=lambda c:[seq(n,s) for n,s,_ in g.P if c(f[n])]; m,v,k=g.train(X(lambda i:i not in(fo,(fo+1)%8)),X(lambda i:i==(fo+1)%8),seed)
    os.makedirs("mind/attack/m",exist_ok=True); r={n:g.rate(m,seq(n,s))[1:] for n,s,_ in g.P if f[n]==fo}; torch.save(m.state_dict(),out+".pt"); np.savez(out+".npz",**r)
    print("DONE",t,"val",round(v,3),"step",k,"test",round(sum(x.sum() for x in r.values())/sum(map(len,r.values())),3),flush=True)
