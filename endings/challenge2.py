from challenge import *
def runs(W,N,k=6): 
    r=random.Random(2); o=[]
    for i in range(k): a=0 if len(W)<=N else r.randrange(len(W)-N); o.append(score(pour(W[a:a+N]),R=30)[1])
    return np.mean(o),np.std(o)
def vr(N,f=lambda T:T,k=6):
    o=[]
    for i in range(k):
        r=random.Random(i); P=vo[:]; r.shuffle(P); q=[];c=0
        for x in P:
            q.append(x); c+=sum(map(len,x[1]))
            if c>=N: break
        o.append(score(f(q),R=30)[1])
    return np.mean(o),np.std(o)
N=8900; it=words(M+"italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt"); de=words("data/raw/rt2026/lm_german.txt")
print("all cut to 8,900 words: mean of 6 cuts (spread)")
for n,W in(("English",en),("Turkish",tur),("Old French",fr),("Latin herbal",lat),("Linnaeus",lin),("Italian",it),("German",de)):
    d=drop(W); print(f"  {n:13s} all words {'%.0f (%.0f)'%runs(W,N):10s} no common words {'%.0f (%.0f)'%runs(d,min(N,len(d))):10s} n {min(N,len(d))}",flush=True)
print("  Voynich       all words %.0f (%.0f)"%vr(N),"  no common words %.0f (%.0f)"%vr(int(N*1.35),nod))
