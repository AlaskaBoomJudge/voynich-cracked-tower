"""Tiny GPT over signs. usage: gpt.py run fold [told] [seed]  -> twins/ai/gpu/*.npz"""
import sys,math,time,json,os

import torch,torch.nn as nn,torch.nn.functional as F,numpy as np
_j=json.load(open("twins/ai/%s.json"%os.environ.get("TXT","zl"))); PG,meta=_j["PG"],_j["meta"]
E=lambda k,v:type(v)(os.environ.get(k,v)); CTX,D,LAY,HEADS,DROP=E("CTX",384),E("D",160),E("LAY",4),E("HEADS",5),E("DROP",.25); POS=E("POS","rel"); DEV="cuda" if torch.cuda.is_available() else "cpu"
def pages():
    P=[]
    for n,L in PG:
        s=[];W=[]
        for i,(l,t,e) in enumerate(L):
            for j,w in enumerate(l):
                a=len(s); s+=list(w)+["=" if (e and j==len(l)-1) else "\n" if j==len(l)-1 else " "]; W.append((i,j,w,a,len(s)))
        if s: P.append((n,s,W))
    return P
P=pages(); AB={"A":"<A>","B":"<B>"}
V=["<pg>","<A>","<B>","<U>"]+sorted({c for _,s,_ in P for c in s}); ix={c:i for i,c in enumerate(V)}
sheet=lambda n:(meta[n].get("Q"),meta[n].get("B"))
def folds(k=8):
    S={}
    for n,s,_ in P: S.setdefault(sheet(n),[]).append((n,len(s)))
    load=[{} for _ in range(k)]; f={}
    g=lambda sh:(meta[S[sh][0][0]].get("H"),meta[S[sh][0][0]].get("L"))
    for sh in sorted(S,key=lambda x:(-sum(c for _,c in S[x]),str(x))):
        z=sum(c for _,c in S[sh]); i=min(range(k),key=lambda i:(load[i].get(g(sh),0)*2+load[i].get("all",0)))
        f[sh]=i; load[i][g(sh)]=load[i].get(g(sh),0)+z; load[i]["all"]=load[i].get("all",0)+z
    return {n:f[sheet(n)] for n,_,_ in P}
class Block(nn.Module):
    def __init__(s,p):
        super().__init__(); s.a=nn.LayerNorm(D); s.b=nn.LayerNorm(D); s.q=nn.Linear(D,3*D); s.o=nn.Linear(D,D); s.f=nn.Sequential(nn.Linear(D,4*D),nn.GELU(),nn.Linear(4*D,D)); s.d=nn.Dropout(p); s.p=p
    def forward(s,x,mask=None):
        B,T,_=x.shape; q,k,v=s.q(s.a(x)).view(B,T,3,HEADS,D//HEADS).permute(2,0,3,1,4)
        y=F.scaled_dot_product_attention(q,k,v,attn_mask=mask,is_causal=mask is None,dropout_p=s.p if s.training else 0).transpose(1,2).reshape(B,T,D)
        x=x+s.d(s.o(y)); return x+s.d(s.f(s.b(x)))
class GPT(nn.Module):
    def __init__(s,p=DROP):
        super().__init__(); s.e=nn.Embedding(len(V),D); s.pos=nn.Embedding(CTX+1,D); s.d=nn.Dropout(p); s.b=nn.ModuleList(Block(p) for _ in range(LAY)); s.n=nn.LayerNorm(D)
        for m in s.modules():
            if isinstance(m,(nn.Linear,nn.Embedding)): nn.init.normal_(m.weight,std=.02)
    def forward(s,x):
        T=x.shape[1]; h=s.e(x); mask=None
        if POS=="abs": h=h+s.pos(torch.arange(T,device=x.device))
        else:
            i=torch.arange(T,device=x.device); g=(i[None]-i[:,None]).float(); sl=2.0**(-8*torch.arange(1,HEADS+1,device=x.device)/HEADS); mask=(g[None]*sl[:,None,None]).masked_fill(g[None]>0,float("-inf"))[None]
        h=s.d(h)
        for b in s.b: h=b(h,mask)
        return F.linear(s.n(h),s.e.weight)
def seq(n,s,told):
    tag=["<pg>",AB.get(meta[n].get("L"),"<U>") if told else "<U>"]; return np.array([ix[c] for c in tag+list(s)])
def batch(X,rng,B=E("BS",32),T=E("T",CTX)):
    w=np.array([len(x) for x in X],float); out=[]
    for i in rng.choice(len(X),B,p=w/w.sum()):
        x=X[i]; a=0 if len(x)<=T+1 or rng.random()<.2 else rng.integers(0,len(x)-T); y=x[a:a+T+1]; y=np.concatenate([y,-np.ones(T+1-len(y),int)]) if len(y)<T+1 else y; out.append(y)
    y=torch.tensor(np.array(out)); y=y.to(DEV); return y[:,:-1].clamp(min=0),y[:,1:]
@torch.no_grad()
def rate(m,x,step=max(1,min(128,CTX//3))):   # unchanged at CTX 384
    """bits for every sign, each with up to CTX signs of page context"""
    m.eval(); n=len(x)-1; r=np.zeros(n); a=0
    while a<n:
        b=min(n,a+(CTX if a==0 else step)); st=max(0,b-CTX); lp=F.log_softmax(m(torch.tensor(x[st:b],device=DEV)[None])[0].float(),-1).cpu(); t=torch.tensor(x[st+1:b+1]); q=-lp[torch.arange(len(t)),t].numpy()/math.log(2); r[a:b]=q[a-st:]; a=b
    return r
def loss(m,X): r=[rate(m,x) for x in X]; return sum(x[1:].sum() for x in r)/sum(len(x)-1 for x in r)
def train(TR,VA,seed=0,steps=E("STEPS",3000),lr=E("LR",1e-3),pat=3,every=250,log=print,limit=6000):
    torch.manual_seed(seed); rng=np.random.default_rng(seed); m=GPT().to(DEV); o=torch.optim.AdamW(m.parameters(),lr=lr,weight_decay=E("WD",.1),betas=(.9,.98)); best=(9,None,0); t0=time.time(); run=0; k0=0; CK="twins/ai/gpu/ck_"+"_".join([os.environ.get("TXT","zl"),os.environ.get("TAG","small_")]+sys.argv[2:])+".pt"   # resume after a crash
    if os.path.exists(CK): c=torch.load(CK,map_location="cpu",weights_only=False); m.load_state_dict(c["m"]); o.load_state_dict(c["o"]); best=c["best"]; run=c["run"]; k0=c["k"]; rng.bit_generator.state=c["r"]; torch.set_rng_state(c["t"]); DEV=="cuda" and torch.cuda.set_rng_state(c["g"]); log("resumed at",k0)
    for k in range(k0+1,steps+1):
        for g in o.param_groups: g["lr"]=lr*min(1,k/150)*(.1+.45*(1+math.cos(math.pi*k/steps)))
        m.train(); x,y=batch(TR,rng); L=F.cross_entropy(m(x).flatten(0,1),y.flatten(),ignore_index=-1); o.zero_grad(); L.backward(); nn.utils.clip_grad_norm_(m.parameters(),1.); o.step(); run=.98*run+.02*L.item()/math.log(2) if k>1 else L.item()/math.log(2)
        if k%every==0:
            v=loss(m,VA); log(f"{k} train {run:.3f} val {v:.3f} {time.time()-t0:.0f}s",flush=True)
            if v<best[0]: best=(v,{a:b.clone() for a,b in m.state_dict().items()},k)
            elif k-best[2]>=pat*every: break
            if time.time()-t0>limit: break
            torch.save(dict(m=m.state_dict(),o=o.state_dict(),best=best,run=run,k=k,r=rng.bit_generator.state,t=torch.get_rng_state(),g=torch.cuda.get_rng_state() if DEV=="cuda" else None),CK+"~"); os.replace(CK+"~",CK)
    if os.path.exists(CK): os.remove(CK)
    m.load_state_dict(best[1]); return m,best[0],best[2]
if __name__=="__main__":
    fo=int(sys.argv[2]); told="told" in sys.argv; seed=int(sys.argv[-1]) if len(sys.argv)>3 and sys.argv[-1].isdigit() else 0; torch.set_num_threads(int(os.environ.get("TH","3")))
    f=folds(); X=lambda t:[seq(n,s,told) for n,s,_ in P if t(f[n])]; te,va=fo,(fo+1)%8
    m,v,k=train(X(lambda i:i not in(te,va)),X(lambda i:i==va),seed)
    os.makedirs("twins/ai/gpu",exist_ok=True); r={n:rate(m,seq(n,s,told))[1:] for n,s,_ in P if f[n]==te}
    t=("" if os.environ.get("TXT","zl")=="zl" else os.environ["TXT"]+"_")+os.environ.get("TAG","small_")+f"f{fo}{'_told' if told else ''}_s{seed}"; np.savez("twins/ai/gpu/"+t+".npz",**r); torch.save(m.state_dict(),"twins/ai/gpu/"+t+".pt")
    print("DONE",t,"params",sum(p.numel() for p in m.parameters()),"val",round(v,3),"step",k,"test",round(sum(x.sum() for x in r.values())/sum(map(len,r.values())),3))
