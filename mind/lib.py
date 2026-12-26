import os,sys,re,torch,importlib,math,numpy as np
def load(txt,name):
    sd=torch.load(f"tinyai/gpu/{name}.pt",map_location="cpu"); os.environ.update(TXT=txt,D=str(sd["e.weight"].shape[1]),LAY=str(1+max(int(k.split(".")[1]) for k in sd if k.startswith("b."))),HEADS=os.environ.get("HH","4"),CTX="384")
    sys.path.insert(0,"tinyai"); import gpt2; g=importlib.reload(gpt2); m=g.GPT(0).to(g.DEV); sd["pos.weight"]=sd["pos.weight"][:385]; m.load_state_dict(sd); m.eval(); return g,m
def run(g,m,x,scope=None,kill=None,means=None,keep=False):
    """x: B,T. scope: B,T,T bool allowed. kill: set of ('h',layer,head) or ('m',layer)."""
    D,H=g.D,g.HEADS; T=x.shape[1]; i=torch.arange(T,device=x.device); d=(i[None]-i[:,None]).float(); sl=2.0**(-8*torch.arange(1,H+1,device=x.device)/H); mask=(d[None]*sl[:,None,None]).masked_fill(d[None]>0,-1e9)[None]
    if scope is not None: mask=mask.masked_fill(~scope[:,None],-1e9)
    h=m.e(x); R=[h]; A=[]; O=[]; N=[]
    for l,b in enumerate(m.b):
        B=x.shape[0]; q,k,v=b.q(b.a(h)).view(B,T,3,H,D//H).permute(2,0,3,1,4); a=torch.softmax(q@k.transpose(-1,-2)/math.sqrt(D//H)+mask,-1); y=a@v
        if keep: A.append(a); O.append(y)
        if kill:
            for c in kill:
                if c[0]=="h" and c[1]==l: y=y.clone(); y[:,c[2]]=means["h"][l][c[2]]
        h=h+b.o(y.transpose(1,2).reshape(B,T,D)); n=b.f[1](b.f[0](b.b(h))); f=b.f[2](n)
        if keep: N.append((n,f))
        if kill and ("m",l) in kill: f=means["m"][l].expand_as(f)
        h=h+f; R.append(h)
    return torch.nn.functional.linear(m.n(h),m.e.weight),R,A,O,N
def windows(g,names):
    """windows of CTX; only the second half counts, except in a page's first window"""
    X=[];W=[];M=[];C=g.CTX
    for n,s,_ in g.P:
        if n not in names: continue
        x=g.seq(n,s,False); a=0; L=len(x)-1
        while True:
            y=x[a:a+C+1]; w=np.zeros(C,bool); w[(0 if a==0 else C//2):len(y)-1]=True; w[0]&=a>0
            X.append(np.r_[y,np.zeros(C+1-len(y),int)]); W.append(w); M.append((n,a))
            if a+C>=L: break
            a+=C//2
    return torch.tensor(np.array(X)),torch.tensor(np.array(W)),M
