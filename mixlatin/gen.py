"""Whole-book Jackdaw texts in the ZL layout (GPU python): python mixlatin/gen.py N -> cache/jackdaw.json. Each page is written by a copy that never saw its sheet; number of words in each line is given, nothing else."""
import os,sys,json; N=int(sys.argv[1]); os.environ.update(D="80",LAY="3",HEADS="4",CTX="384",DROP="0.1"); sys.argv=["x"]; sys.path[:0]=["tinyai","oneword","cleancore"]
import gpt2 as G,torch; from run import base; torch.set_num_threads(1); f=G.folds(); ix=G.ix; V=G.V; D=G.DEV; M={}
for k in range(8):
    for q,s in enumerate((1,3)): m=G.GPT(0).to(D); m.load_state_dict(torch.load(f"tinyai/gpu/f{k}_s{s}.pt",map_location=D)); m.eval(); M[k,q]=m
END=torch.tensor([ix[c] for c in " \n="],device=D); ban=torch.tensor([ix[c] for c in V if len(c)>1 or c in "?" or not(c.isalpha() or c in " \n=")],device=D); torch.manual_seed(7); P={}
for x in base("ZL"): P.setdefault(x["p"],[]).append(x)
O=[{} for _ in range(N)]
SL=2.0**(-8*torch.arange(1,5,device=D)/4)
def step(m,t,C):
    """one sign further, remembering the last 384 (same model as gpt2.py, attention kept in memory)"""
    import torch.nn.functional as F
    h=m.e(t)[:,None]
    for l,b in enumerate(m.b):
        B=len(t); q,k,v=b.q(b.a(h)).view(B,1,3,4,20).permute(2,0,3,1,4); k,v=(k,v) if C[l] is None else (torch.cat([C[l][0],k],2)[:,:,-384:],torch.cat([C[l][1],v],2)[:,:,-384:]); C[l]=(k,v); T=k.shape[2]
        g=(torch.arange(T,device=D)-T+1).float()[None]*SL[:,None]; y=F.scaled_dot_product_attention(q,k,v,attn_mask=g[None,:,None]).transpose(1,2).reshape(B,1,80); h=h+b.o(y); h=h+b.f(b.b(h))
    return F.linear(m.n(h)[:,0],m.e.weight)
TI=torch.arange(len(V),device=D)
@torch.no_grad()
def page(p,q,B):
    L=P[p]; want=[ix["=" if x["end"] else "\n"] if j==len(x["w"])-1 else ix[" "] for x in L for j in range(len(x["w"]))]; W=torch.tensor(want+[ix["\n"]],device=D); n=len(want); m=M[f[p],q]; C=[None]*3
    step(m,torch.full((B,),ix["<pg>"],device=D),C); g=step(m,torch.full((B,),ix["<U>"],device=D),C); S=[]; c=torch.zeros(B,dtype=torch.long,device=D); wl=c.clone()
    if a==0: # check against the plain model
        x=torch.full((1,2),ix["<U>"],device=D); x[0,0]=ix["<pg>"]; print("same as gpt2.py:",float((m(x)[0,-1]-g[0]).abs().max()),flush=True)
    while True:
        g=g.float(); g[:,ban]=-1e9; g[(wl==0)[:,None]&torch.isin(TI,END)[None]]=-1e9
        t=torch.multinomial(torch.softmax(g,-1),1)[:,0]; e=torch.isin(t,END)|(wl>=13); t=torch.where(e,W[c.clamp(max=n)],t); S.append(torch.where(c<n,t,-1)); wl=torch.where(e,0,wl+1); c+=e
        if len(S)%20==0 and not (c<n).any(): break
        g=step(m,t,C)
    S=torch.stack(S,1).cpu(); ln=(S>=0).sum(1)
    o=[]
    for b in range(B):
        w=[];y=""
        for t in S[b,:ln[b]].tolist():
            if V[t] in " \n=": w.append(y); y=""
            else: y+=V[t]
        k=0;r=[]
        for x in L: r.append(w[k:k+len(x["w"])]); k+=len(x["w"])
        assert k==len(w); o.append(r)
    return o
for a,p in enumerate(P):
    o=page(p,0,N//2)+page(p,1,N-N//2)
    for b in range(N): O[b][p]=o[b]
    if a%20==0: print(a,p,o[0][0],flush=True); 
json.dump(O,open("mixlatin/cache/jackdaw.json","w"))
