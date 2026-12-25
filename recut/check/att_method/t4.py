from costlib import *
# claim 3: how much of the order bits is the word-end/word-start tie? raw seam book, seam book taught by shuffled words (pure rote), smoothed, and transfer to unseen true pages
def split(s,B=500):
    H=[[],[]]; n=0
    for l in lines_(s): H[(n//B)%2].append([((0,n),w) for w in l]); n+=len(l)
    return [[x for l in h for x in l] for h in H]
def bestl(s):
    """smoothing that best predicts the start signs on the other half"""
    p=[a for a,_ in s]; w=[b for _,b in s]; tot=collections.Counter()
    for k in(0,1):
        q=collections.defaultdict(collections.Counter); al=collections.Counter()
        for i in range(1,len(w)):
            if p[i]==p[i-1] and (i//500)%2==k: q[w[i-1][-2:]][w[i][:2]]+=1; al[w[i][:2]]+=1
        n=sum(al.values()); K=len(al)
        for i in range(1,len(w)):
            if p[i]==p[i-1] and (i//500)%2!=k:
                c=q.get(w[i-1][-2:],{}); m=sum(c.values()) if c else 0; pr=(al[w[i][:2]]+.5)/(n+.5*(K+500))
                for l in(1,2,5,10,20,50,100,200,500,1000,3000): tot[l]+=math.log2(((c.get(w[i][:2],0) if c else 0)+l*pr)/(m+l))
    return tot.most_common(1)[0][0]
import math
T={"Voynich ZL 23":VS["ZL","23"],"Voynich IT 23":VS["IT","23"],"Voynich ZL 1":VS["ZL","1"],"Voynich IT 1":VS["IT","1"],"V4135":nfd(cat(P4)),"Salamanca":real("Salamanca"),"Paris":real("Paris"),"Brussels":real("Brussels"),"Vienna 2875":real("Vienna 2875"),"F065":real("F065"),"F137":real("F137"),"F112":real("F112"),"Egerton":latin(HID["latin"][0]),"Platearius":latin(HID["latin"][2]),"Torrella":latin(HID["latin"][3])}
J=Job("t4"); BL={}
for f,s in T.items():
    s=s[:N]; L=lines_(s); J.fam(f,L); l=BL[f]=bestl(s)
    V={("true",0):s}
    for k in(1,2,3): V["raw",k]=seam(s,k+20); V["rote",k]=seam(s,k+20,rnd=True); V["smooth",k]=seam(s,k+20,l=l)
    for (n,k),x in V.items():
        X=lines_(x); J.put(f,(n,k,0),X)
        for z in((31,32,33) if n=="true" else (31,32)): J.put(f,(n,k,z),pshuf(X,z))
    H=split(s)
    for h in(0,1):
        A,B=H[h],H[1-h]; BB=lines_(B)
        J.put(f,("A",h,0),BB,lines_(A))
        for k in(1,2,3): J.put(f,("shuf",h,k),BB,pshuf(lines_(A),40+k)); J.put(f,("seamA",h,k),BB,lines_(seam(A,50+k,l=l))); J.put(f,("seamAraw",h,k),BB,lines_(seam(A,50+k)))
R=J.run(2)
def D(f,n,k): b,w=R[f,n,k,0]; return (np.mean([R[f,n,k,z][0] for z in(31,32,33) if (f,n,k,z) in R])-b)/w
print("order bits a word. raw = project seam book; rote = same recipe taught by the same words in shuffled order (true answer 0); smooth = counts evened out by the amount that predicts the other half best")
print("transfer = bits saved on unseen TRUE pages after reading a seam book of the other half, as share of bits saved after reading the true other half (each against the shuffled other half)")
for f in T:
    t=D(f,"true",0); q={n:[D(f,n,k) for k in(1,2,3)] for n in("raw","rote","smooth")}; g=lambda n:f"{np.mean(q[n]):.3f} ({100*min(q[n])/t:.0f} to {100*max(q[n])/t:.0f}%)"
    a=np.mean([np.mean([R[f,"shuf",h,k][0] for k in(1,2,3)])-R[f,"A",h,0][0] for h in(0,1)]); b=[np.mean([np.mean([R[f,"shuf",h,k][0]-R[f,n,h,k][0] for k in(1,2,3)]) for h in(0,1)]) for n in("seamA","seamAraw")]
    w=np.mean([R[f,"A",h,0][1] for h in(0,1)])
    print(f"{f:14s} true {t:.3f} | raw {g('raw')} | rote {g('rote')} | smooth(l={BL[f]}) {g('smooth')} | transfer: true {a/w:.3f}, smoothed seam {b[0]/w:.3f} = {100*b[0]/a:.0f}%, raw {100*b[1]/a:.0f}%",flush=True)
