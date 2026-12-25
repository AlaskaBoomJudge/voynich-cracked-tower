"""Own scorer (processor only). bits per sign for a token list, copy chosen by group. Word end counted once."""
import os; os.environ.setdefault("CUDA_VISIBLE_DEVICES",""); os.environ.update(D="80",LAY="3",HEADS="4",CTX="384",DROP="0.1",TXT="zl")
import sys; import gpt2 as G, torch, numpy as np
torch.set_num_threads(4); C=G.CTX; ENDS=[G.ix[c] for c in " \n="]; _M={}
def model(path):
    if path not in _M: m=G.GPT(0); m.load_state_dict(torch.load(path,map_location="cpu")); m.eval(); _M[path]=m
    return _M[path]
@torch.no_grad()
def score(s,path):
    """s: list of signs. returns bits per sign (ends pooled)"""
    m=model(path); x=np.array([G.ix["<pg>"],G.ix["<U>"]]+[G.ix.get(c,G.ix["?"]) for c in s]); n=len(x)-1; out=np.zeros(n); a=0
    while a<n:
        b=min(n,a+(C if a==0 else 64)); st=max(0,b-C); p=torch.softmax(m(torch.tensor(x[st:b])[None])[0].double(),-1).numpy()[a-st:]; t=x[a+1:b+1]
        q=p[np.arange(len(t)),t]; e=np.isin(t,ENDS); q[e]=p[e][:,ENDS].sum(1); out[a:b]=-np.log2(q); a=b
    return out[1:]
