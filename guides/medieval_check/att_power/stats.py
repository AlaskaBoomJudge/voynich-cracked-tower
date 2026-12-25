from base import *
def lab(s,K):
    c=collections.Counter(w for _,x in s for w in x); ix={w:i for i,(w,_) in enumerate(c.most_common(K))}
    return [np.array([ix.get(w,K) for w in x]) for _,x in s]
def MI(L,K,d=1):
    M=np.zeros((K+1,K+1))
    for u in L:
        if len(u)>d: np.add.at(M,(u[:-d],u[d:]),1)
    n=M.sum(); P=M/n; a=P.sum(1,keepdims=True); b=P.sum(0,keepdims=True); m=P>0
    return (P[m]*np.log2(P[m]/(a@b)[m])).sum(), M[:K,:K].sum()
def MIcom(M):pass
def blocks(s,b=500):
    W=[w for _,x in s for w in x]; return [(i,W[i:i+b]) for i in range(0,len(W),b)]
def stat(nm,s):
    c=collections.Counter(w for _,x in s for w in x); n=sum(c.values()); f=[v for _,v in c.most_common()]
    s=blocks(s); rng=np.random.default_rng(1); o=[]; pr=0
    for d in(1,2,3):
        L=lab(s,100); m,pp=MI(L,100,d); z=[MI([rng.permutation(u) for u in L],100,d)[0] for _ in range(20)]; o.append((m-np.mean(z),np.std(z)));
        if d==1: pr=pp
    # half to half: does half 1 predict half 2 pairs (common words only) - "own" of ruler
    ow=N=0
    for T1,t,Y,u in pairup(s,500): ow+=own(t,Y); N+=sum(x.sum() for x in Y.C)
    # rank-correlation-free: pairs per half among the 130 common
    H=halves(s,500); T=S(H[0],130)
    print(f"{nm:26s} n {n:6d} kinds {len(c):5d} | cover40 {100*sum(f[:40])/n:.0f} 100 {100*sum(f[:100])/n:.0f} 130 {100*sum(f[:130])/n:.0f} top1 {100*f[0]/n:.1f} 130th {f[129]} | next-door pairs both in top100 {pr:.0f} | half: pairs d1-3 top130 {sum(x.sum() for x in T.C):.0f} | bits d1 {o[0][0]:.3f} d2 {o[1][0]:.3f} d3 {o[2][0]:.3f} (sd {o[0][1]:.3f}) | half predicts half {1000*ow/N:.0f}/1000 pairs, total {ow:.0f}",flush=True)
if __name__=="__main__":
    for e,h in(("ZL","23"),("IT","23"),("ZL","1"),("IT","1")): stat(f"Voynich {e} {h}",vtext(e,h))
    for i in(1,2): stat(f"seam {i} ZL",vtext("ZL","23",i)); stat(f"selfcopy {i}",made(f"data__controls__selfcitation__selfcite_seed{i}.txt",20000))
    stat("Naibbe",made("data__controls__naibbe__greshko_nathist_output_ciphertext.txt",21700))
    for l in("Spanish","English","German","Hungarian","Turkish","Hebrew","Korean"): stat(l+" gospels",gospel(l,21700))
    for l in HID:
        for h in HID[l]: stat(h[:26],cut(book(h),21700))
    stat("Chirino 10481",cut(book(HID["castilian"][0]),10481)); stat("Egerton 10481",cut(book(HID["latin"][0]),10481))
