"""Place in book, late plants, word counts, features, letter-sharing topics, natural real topics."""
import sys; sys.path.insert(0,"../words")
from words import *
from score import report
import words
D=voy(); rng=np.random.default_rng(11)
row="scribe1 plants v jars"; row2="scribe2 plants v bathing"
CLF={r:Clf(*loadp(r)[:2]) for r in ROWS}
def say(nm,A,B,r=row):
    f=feats(A,B); p=CLF[r].p(f[None])[0]; print(f"{nm:52s} sheets {len(A)}v{len(B)} words {sum(map(len,A))}v{sum(map(len,B))} | top10 {f[0]:.2f} r50 {f[1]:.2f} r200 {f[2]:.2f} ALL {f[8]:.2f} spelling {f[3]:.2f} inside {f[7]:.2f} | shift {p[2]+p[3]:.2f} subject {p[1]+p[3]:.2f}",flush=True); return f
H=D["1","A","H"]; J=D["1","A","P"]; ks=list(H); jars=list(J.values())
early=[H[k] for k in ks if k[0] not in "OQ"]; late=[H["O1"],H["Q1"]]
print("== A. place in the book, scribe 1 style A")
say("all plants v jars",list(H.values()),jars); say("early plants v jars",early,jars); say("LATE plants (among jars) v jars",late,jars); say("early plants v LATE plants",early,late)
say("plants quires A-C v D-G",[H[k] for k in ks if k[0] in "ABC"],[H[k] for k in ks if k[0] in "DEFG"])
# projection: how far along early->jars do late plants and each held-out early sheet lie, common 200 words
top=[w for w,_ in Counter(w for s in early+jars+late for w in s).most_common(200)]
def fr(S): c=Counter(w for s in S for w in s); n=sum(map(len,S)); return np.array([c[w]/n for w in top])
r=(fr(early)+fr(jars))/2+1e-4
def pos(x,E,Jj): e,j=fr(E),fr(Jj); d=(j-e)/r; return float(((fr([x])-e)*d).sum()/((j-e)*d).sum())
pe={k:pos(H[k],[H[q] for q in ks if q[0] not in "OQ" and q!=k],jars) for k in ks if k[0] not in "OQ"}
print("position 0=other early plants, 1=jars. early sheets left out:",{k:round(v,2) for k,v in pe.items()})
print(" late plants:",{k:round(pos(H[k],early,jars),2) for k in("O1","Q1")}," each jar sheet left out:",{k:round(pos(J[k],early,[J[q] for q in J if q!=k]),2) for k in J})
print("== B. drop one jar sheet"); 
for k in J: say("without "+k,list(H.values()),[J[q] for q in J if q!=k])
print("== C. scribe 2: drop one sheet")
P=D["2","B","H"]; B=D["2","B","B"]
for k in P: say("without plants "+k,[P[q] for q in P if q!=k],list(B.values()),row2)
print("== D. how many common words really move (sheet bootstrap of rate difference, |z|>2)")
for r_,(a,b) in ROWS.items():
    A_,B_=[list(D[g].values()) for g in(a,b)]; f,tp,rw,dd,_,ra,rb=feats(A_,B_,True)
    def se(S): # ratio-estimator sd
        n=np.array([len(s) for s in S],float); M=np.array([[Counter(s)[w] for w in tp[:50]] for s in S],float); q=M.sum(0)/n.sum(); e=M-q*n[:,None]; k=len(S); return np.sqrt((e**2).sum(0)*k/(k-1))/n.sum()
    # floor by pure counting error so 3 lucky-equal sheets do not give tiny errors
    nA,nB=sum(map(len,A_)),sum(map(len,B_)); m=(ra[:50]*nA+rb[:50]*nB)/(nA+nB); fl=np.sqrt(m*(1/nA+1/nB)); s=np.maximum(np.sqrt(se(A_)**2+se(B_)**2),fl); z=(rb[:50]-ra[:50])/s
    ch=np.abs(rb[:50]-ra[:50])/rw[:50]
    print(r_,"top10 with |z|>2:",int((abs(z[:10])>2).sum()),"of 10; top50:",int((abs(z)>2).sum()),"of 50; |z|>3:",int((abs(z)>3).sum()),"| plain median relative change top10",round(float(np.median(ch[:10])),2),"top50",round(float(np.median(ch)),2)); print("   ",[(w,round(float(q),1)) for w,q in zip(tp[:10],z[:10])])
