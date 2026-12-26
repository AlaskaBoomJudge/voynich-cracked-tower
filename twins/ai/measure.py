"""measure.py <copy.pt> <out.npz> <fold>; env TXT D LAY HEADS. All pairs of signs with 80+ uses, on pages this copy never saw; plus the same from neighbor counts."""
import sys;sys.path.insert(0,'twins/ai')
from gpt2 import *
from collections import Counter
fo=int(sys.argv[3]); DEV=="cuda" and torch.cuda.set_per_process_memory_fraction(.08); torch.set_num_threads(3); f=folds(); m=GPT(0).to(DEV); m.load_state_dict(torch.load(sys.argv[1],map_location=DEV)); m.eval()
C=Counter(c for _,s,_ in P for c in s if c not in " \n=?"); L=[c for c,n in C.most_common() if n>=80]; n=len(L); LI=[ix[c] for c in L]; LT=torch.tensor(LI,device=DEV); rng=np.random.default_rng(0); W=int(os.environ.get("W",160)); NS=int(os.environ.get("NS",120))
top={g:{i for i,(l,t,e) in enumerate(K) if t} for g,K in PG}
te=[(seq(g,s,0),np.r_[False,False,np.array([i in top[g] for i,_,w,a,b in w_ for _ in range(a,b)])]) for g,s,w_ in P if f[g]==fo]
@torch.no_grad()
def lps(x,step=128):   # log2 p over all signs, for each place 1..n
    N=len(x)-1; R=np.zeros((N,n),np.float32); a=0
    while a<N:
        b=min(N,a+(CTX if a==0 else step)); st=max(0,b-CTX); lp=torch.log_softmax(m(torch.tensor(x[st:b],device=DEV)[None])[0].float(),-1)[:,LT]/math.log(2); R[a:b]=lp.cpu().numpy()[a-st:]; a=b
    return R
B=[lps(x) for x,_ in te]   # B[k][p-1] = guess for place p
# neighbor counts from the training pages (same 6 groups)
A=len(V); M=np.full((A,A),.5)
for g,s,_ in P:
    if f[g] not in(fo,(fo+1)%8):
        x=seq(g,s,0); np.add.at(M,(x[:-1],x[1:]),1)
LN=np.log2(M/M.sum(1,keepdims=True))   # log p(next|this)
occ={i:[(k,p) for k,(x,_) in enumerate(te) for p in np.flatnonzero(x==LI[i]) if p>=3] for i in range(n)}
al=[];LF=[];CF=[];CN=[];TOP=[]          # every occurrence: AI left, count left, count right
for i in range(n):
    for k,p in occ[i]: x=te[k][0]; al.append(i); LF.append(B[k][p-1]); CF.append(LN[x[p-1]][LI]); CN.append(LN[LI,x[p+1]] if p+1<len(x) else np.zeros(n)); TOP.append(te[k][1][p])
al=np.array(al);LF,CF,CN=(np.array(z,np.float32) for z in(LF,CF,CN)); TOP=np.array(TOP)
si=[];SF=[];SN=[];ST=[]                 # sample: AI on the next 3 signs with each shape put in
with torch.no_grad():
    for i in range(n):
        q=[(k,p) for k,p in occ[i] if p+4<=len(te[k][0])]

        q=[q[j] for j in rng.permutation(len(q))[:NS]]
        if not q: continue
        w=[np.r_[(y:=te[k][0][max(0,p-W+4):p+4]),np.zeros(W-len(y),int)] for k,p in q]; ln=torch.tensor([min(p+4,W) for k,p in q],device=DEV); X=torch.tensor(np.array(w),device=DEV); r=torch.arange(len(q),device=DEV); nx=np.zeros((len(q),n),np.float32)
        for j in range(n):
            for h in range(0,len(q),30):   # small batches: the card is shared
                Y=X[h:h+30].clone(); u=r[:len(Y)]; l_=ln[h:h+30]; Y[u,l_-4]=LI[j]; lp=torch.log_softmax(m(Y).float(),-1)/math.log(2); nx[h:h+30,j]=sum(lp[u,l_-5+z,Y[u,l_-4+z]] for z in(1,2,3)).cpu().numpy()
        si+=[i]*len(q); SN.append(nx); SF.append(np.array([B[k][p-1] for k,p in q])); ST+=[te[k][1][p] for k,p in q]
E=m.e.weight[LT].detach().float().cpu().numpy()
np.savez_compressed(sys.argv[2],L=np.array(L),count=[C[c] for c in L],emb=E,al=al,LF=LF,CF=CF,CN=CN,top=TOP,si=np.array(si),SF=np.concatenate(SF),SN=np.concatenate(SN),st=np.array(ST)); print(sys.argv[2],n,len(al))
