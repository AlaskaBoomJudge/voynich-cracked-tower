from costlib import *
# claim 3 again, fair transfer: read a seam book built from one half, then the TRUE other half; baseline = that same seam book with its words shuffled (t4 used the shuffled true half, which has more of the right words, so t4's transfer rows are void)
def split(s,B=500):
    H=[[],[]]; n=0
    for l in lines_(s): H[(n//B)%2].append([((0,n),w) for w in l]); n+=len(l)
    return [[x for l in h for x in l] for h in H]
T={"Voynich ZL 23":VS["ZL","23"],"Voynich IT 23":VS["IT","23"],"Voynich ZL 1":VS["ZL","1"],"Voynich IT 1":VS["IT","1"],"V4135":nfd(cat(P4)),"Salamanca":real("Salamanca"),"Paris":real("Paris"),"Brussels":real("Brussels"),"F065":real("F065"),"F137":real("F137"),"Egerton":latin(HID["latin"][0]),"Torrella":latin(HID["latin"][3])}
J=Job("t6")
for f,s in T.items():
    s=s[:N]; J.fam(f,lines_(s)); H=split(s)
    for h in(0,1):
        A,B=H[h],lines_(H[1-h]); LA=lines_(A); J.put(f,("t",h,0,0),B,LA)
        for k in(1,2,3):
            J.put(f,("t",h,0,k),B,pshuf(LA,60+k)); x=lines_(seam(A,70+k)); J.put(f,("s",h,k,0),B,x); J.put(f,("s",h,k,1),B,pshuf(x,80+k))
            # true text of half A with words redrawn is not possible, so also: true half swapped only among words sharing two signs at each end (keeps the seam and the exact words)
            r=random.Random(90+k); O=[list(l) for l in LA]; g=collections.defaultdict(list)
            for i,l in enumerate(LA):
                for j,w in enumerate(l): g[0 if j==0 else 2 if j==len(l)-1 else 1,w[:2],w[-2:]].append((i,j))
            for p in g.values():
                q=p[:]; r.shuffle(q)
                for (i,j),(a,b) in zip(p,q): O[i][j]=LA[a][b]
            J.put(f,("d",h,k,0),B,O)
R=J.run(2)
print("order bits a word saved on unseen true pages by the ORDER of what was read first: true half; seam book of that half; share")
for f in T:
    w=np.mean([R[f,"t",h,0,0][1] for h in(0,1)]); a=np.mean([np.mean([R[f,"t",h,0,k][0] for k in(1,2,3)])-R[f,"t",h,0,0][0] for h in(0,1)])/w
    b=[np.mean([R[f,"s",h,k,1][0]-R[f,"s",h,k,0][0] for h in(0,1)])/w for k in(1,2,3)]; d=np.mean([np.mean([R[f,"t",h,0,k][0]-R[f,"d",h,k,0][0] for k in(1,2,3)]) for h in(0,1)])/w
    print(f"{f:14s} true {a:.3f} | seam book {np.mean(b):.3f} = {100*np.mean(b)/a:.0f}% ({100*min(b)/a:.0f} to {100*max(b)/a:.0f}) | true half with like-ended words swapped {100*d/a:.0f}%",flush=True)
