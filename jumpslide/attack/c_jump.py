"""The claimant's own pieces, taken apart: who carries each section's jump, paragraph starts, matched gap, equal weights, transcription"""
import sys; sys.path[:0]=["jumpslide/attack","jumpslide"]
from b_known import *
rng=np.random.default_rng(3)
def fl(q,w=None): x=R.flip([a for _,a,_ in q],[1. for _ in q] if w else [a for *_,a in q],rng,20000); return f"{x[0]:+.2f} p {x[1]:.4f}"
for src in("ZL","IT"):
    P=load(src); T={n:[(l[0],l[3]) for l in L] for n,L in P.items()}
    for use in("both","pairs","choices"):
        o=blocks(R.Text(T,use=use))
        for g,q in o.items():
            if len(q)>3: print(src,use,g[:9],fl(q),"| equal weights",fl(q,1),"| worst p, one sheet out",max((fl([x for x in q if x is not y]).split("p ")[1],y[0]) for y in q),"| sheets above 0:",sum(a>0 for _,a,_ in q),"of",len(q),{s:round(float(a),1) for s,a,_ in q} if use=="both" else "")
        a=sum((q for g,q in o.items() if g[:5]=="plant"),[]); print(src,use,"plants A+B",fl(a)); print(src,use,"all but stars",fl(sum((q for g,q in o.items() if g[:5]!="stars"),[])))
    # plant pages: is the bottom half unlike the top half because a new paragraph starts?
    W=R.Text(T).pieces(5); X={1:[],2:[]}
    t=R.Text(T); Zt=t.pieces(5)
    for g in G:
        if g[:5]!="plant": continue
        A=defaultdict(lambda:defaultdict(lambda:[0,0]))
        for n in t.L:
            if BL[n][0]!=g: continue
            par=[p for _,p,_,top in P[n] if not top]; k="one paragraph" if P[n][-1][1]==1 else "several"
            a=A[BL[n][1]][k]; a[0]+=float(Zt[n][0][0]@Zt[n][0][1]); a[1]+=Zt[n][1][0]*Zt[n][1][1]
        for k in("one paragraph","several"): z=[d[k] for d in A.values() if k in d]; print(src,g[:8],k,"pages, top half with bottom half: %.2f (%d sheets)"%(1e3*sum(x[0] for x in z)/sum(x[1] for x in z),len(z)))
    # match page length: jump in short, middle and long plant pages; and halves with the two lines at the inner cut dropped
    def cut(T,k): 
        o={}
        for n,L in T.items():
            b=[i for i,(w,top) in enumerate(L) if not top]; h=len(b)//2; o[n]=[l for i,l in enumerate(L) if i not in(b[h-k//2-k%2:h+k//2] if k else [])] if len(b)>=6 and BL[n][0] not in LONG else L
        return o
    for k in(1,2,3):
        o=blocks(R.Text(cut(T,k))); a=[x for g,q in o.items() if g[:5]=="plant" for x in q]; print(src,k,"lines dropped at the middle cut of the page (the turn loses the title lines): plants A",fl(o[[g for g in G if 'plants A' in g][0]]),"| plants A+B",fl(a))
    # words with a doubtful reading: agreement of the two transcriptions
A,B=load("ZL"),load("IT"); same=tot=0; T2={}
for n in A:
    if n not in B: continue
    o=[]
    for x,y in zip(A[n],B[n]):
        ok=len(x[0])==len(y[0]); o.append(([w if ok and w==v else "?" for w,v in zip(x[0],y[0])] if ok else ["?"]*len(x[0]),x[3])); tot+=len(x[0]); same+=sum(w!="?" for w in o[-1][0])
    T2[n]=o
print("words read alike in both: %.2f"%(same/tot)); o=blocks(R.Text(T2)); [print("  only those:",g[:9],fl(q)) for g,q in o.items() if len(q)>3]; x=R.tests(R.Text(T2),0,2000,ks=(5,)); print("  all jump",x["jump turn"],"fade",x["fade5"]["c"]*1e3,x["fade5"]["p"])
# fade without neighbors, without shared paragraphs' cut lines
for src in("ZL","IT"):
    P=load(src); T={n:[(l[0],l[3]) for l in L] for n,L in P.items()}; t=R.Text(T)
    for K in(5,6):
        Z=t.pieces(K); I,J=np.triu_indices(K,1); d=J-I
        for g in LONG+[None]:
            v=[];w=[]
            for s in {BL[n] for n in Z}:
                if s[0] not in LONG or (g and s[0]!=g): continue
                m=sum(Z[n][0]@Z[n][0].T for n in Z if BL[n]==s)[I,J]; k=sum(np.outer(Z[n][1],Z[n][1]) for n in Z if BL[n]==s)[I,J]; a,b_=d==2,d>=4; v.append((m[a].sum()/k[a].sum()-m[b_].sum()/k[b_].sum())*1e3); w.append((1/(1/k[a].sum()+1/k[b_].sum()))**.5)
            print(src,K,"pieces, 2 steps against 4+ steps,",g or "both","%.2f p %.3f n%d"%test(np.array(v),np.array(w),rng))
