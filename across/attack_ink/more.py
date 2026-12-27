"""Follow-ups on the stars: rank version, sheet swaps, how special rank 1 of 24 is, where the dark ink starts and stops."""
import itertools,numpy as np; from scipy.stats import rankdata; from stars import *; from sheets import vals,PE,P4
g=np.random.default_rng(5); ex=[l for l in LV if l not in(104,115)]
print("rank version of the arrow")
for t,D in(("own 2014",H),("own 2004",O),("starink",F)):
    for l in(LV,ex): arrow(np.apply_along_axis(rankdata,0,table(D,leaves=l)),l,tag=f"ranks {t} {len(l)} leaves")
print("\norder of the four page ends along a leaf (12 orders, both ways count as one): where does front top, front foot, back top, back foot come?")
for t,D in(("own 2014",H),("own 2004",O),("starink",F)):
    for l in(LV,ex):
        c,_=arrow(table(D,leaves=l),l,show=False); q=[p for p in itertools.permutations(range(4)) if p[0]<p[-1]]; v=np.array([sum(c[a,b] for a,b in zip(p,p[1:])) for p in q]); print(f"  {t} {len(l)} leaves: rank {int((v>v[q.index((0,1,2,3))]+1e-9).sum()+1)}/12; best",["FT FF BT BF".split()[i] for i in q[int(v.argmax())]])
print("\nfolded order against its three swaps, sheet by sheet (sign flips over sheets, smallest possible p .0625 for 5)")
sw={"back leaf first":(2,3,0,1),"backs before fronts":(1,0,3,2),"both":(3,2,1,0)}
def sc(T,B,s,q): return np.mean([B[s,i]*T[s,j] for i,j in zip(q,q[1:])])
for t,D in(("own 2014",H),("own 2004",O),("starink",F)):
    T,B,_=vals(D)
    for R in([0,1,2,3,4],[0,2,3,4]):
        o=[]
        for k,q in sw.items():
            d=np.array([sc(T,B,s,(0,1,2,3))-sc(T,B,s,q) for s in R]); fl=np.mean([abs(np.dot(e,d))>=abs(d.sum())-1e-9 for e in itertools.product((1,-1),repeat=len(R))]); o.append(f"{k} {d.mean():+.2f}, {int((d>0).sum())}/{len(R)}, p {fl:.3f}")
        print(" ",t,len(R),"sheets |"," | ".join(o))
print("\nhow often does the folded order come first of 24 when ink has no direction? pages of one sheet alike, ends of a page alike")
def rank1(gen,n=1500):
    c=0; rs=[]
    for _ in range(n):
        T,B=gen(); T,B=T.copy(),B.copy()
        for X in(T,B):
            for k in((0,2),(1,3)): X[:,k]=(X[:,k]-np.nanmean(X[:,k]))/np.nanstd(X[:,k])
        m=np.array([np.mean([(B[:5,i]*T[:5,j]).mean() for i,j in zip(q,q[1:])]) for q in PE]); rs.append((m>m[0]+1e-9).sum()+1)
    return np.mean(np.array(rs)==1),np.mean(np.array(rs)<=3)
def flat(noiseFT=.5,switch=False):
    sh=g.standard_normal((6,1))*.4; lf=np.repeat(g.standard_normal((6,2))*.7,2,1); pg=g.standard_normal((6,4))*.35; b=sh+lf+pg; T=b+g.standard_normal((6,4))*.35; B=b+g.standard_normal((6,4))*.35; T[:,(0,2)]+=noiseFT*g.standard_normal((6,2))
    if switch: B[1,1]+=4.5; T[1,2]+=5
    return T,B
def chain(a=.8):
    T=np.zeros((6,4)); B=T.copy()
    for s in range(6):
        x=g.standard_normal(); w=np.sqrt(1-a*a)
        for k in range(4): T[s,k]=x; x=a*x+w*g.standard_normal(); B[s,k]=x; x=a*x+w*g.standard_normal()
    return T,B
for t,f in(("no direction, steady",lambda:flat(0)),("no direction, front tops loose",lambda:flat(1.)),("same + dark 104v foot, 115r top",lambda:flat(.3,True)),("true folded chain, .8 a step",lambda:chain(.8)),("true folded chain, .9 a step",lambda:chain(.9))): print(f"  {t:34s} first {rank1(f)[0]:.2f}, in the top three {rank1(f)[1]:.2f}")
print("\nink line by line (median dark of the line)")
for p in("f104v","f115r","f105r","f113r"):
    for D,t in((H,"2014"),(O,"2004")): L=sorted({r["L"] for r in D[p]}); print(p,t," ".join("%.0f"%(100*np.median([r["dark"] for r in D[p] if r["L"]==l])) for l in L))
hi=sorted(((round(float(table(H,leaves=[l])[0][k]),2),f"f{l}{'rrvv'[k]} {'top foot'.split()[k%2]}") for l in LV for k in range(4)),reverse=True)[:8]; print("darkest page ends",hi)
