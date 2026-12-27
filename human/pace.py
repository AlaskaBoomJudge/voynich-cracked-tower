"""The owner's question: do page starts look slow (nothing to look back at) and page ends lazy? Paragraph top lines and line edges left out.
Inner words of lines, page cut in five equal parts. length | rare: not found on any other sheet | odd: bits per sign under sign habits learned from the other sheets |
echo: share with an identical or one-sign-off word (3+ signs) in the 10 inner words before, minus the same after shuffling the page's inner words within length."""
from measure import *; import scribe
sys.path[:0]=["human"]
def rows(g):
    S=sheets(g); o=[]
    for si,b in enumerate(S):
        rest=[x for j,x in enumerate(S) if j!=si]; known=set(T.words_of(rest)); H=scribe.Scribe([("x",[(p["name"],p["lines"]) for p in x["pages"]]) for x in rest])
        for pi,p in enumerate(b["pages"]):
            L=[[w for w in l[1:-1] if not RARE_(w)] for ps,l in p["lines"] if not ps]; W=[(w,i/max(1,len(L)-1)) for i,l in enumerate(L) for w in l]
            if len(L)<8 or len(W)<40: continue
            ws=[w for w,_ in W]; ec=lambda X:np.array([float(len(w)>2 and any(w==v or one(w,v) for v in X[max(0,i-10):i])) for i,w in enumerate(X)]); r=random.Random(pi); q=np.zeros(len(ws))
            for _ in range(20): Z=ws[:]; r.shuffle(Z); q+=ec(Z)/20
            # chance must be compared at the same position (fewer words behind the first ten)
            e=ec(ws)-q; bits=[]
            for w in ws: x=[-math.log2(H.base(c,None).get(y,1e-6)) for c,y in H.steps(w,None)]; bits.append(np.mean(x))
            Q=np.array([min(4,int(5*i/len(ws))) for i in range(len(ws))]); o.append((si,np.array([[np.mean(np.array(v)[Q==k]) for k in range(5)] for v in ([len(w) for w in ws],[100*(w not in known) for w in ws],bits,100*e)])))
    return o
if __name__=="__main__":
    out={}
    for n,g in (("plants (A)","home"),("stars (B)","stars"),("bathing (B)","bath")):
        o=rows(g); X=np.array([x for _,x in o]); r=np.random.default_rng(1); print("\n"+n,len(X),"pages, five parts top to bottom"); out[n]={}
        for k,t in enumerate(("word length","rare words %","odd spelling, bits","echo over chance, points")):
            d=lambda Y:(Y[:,k,0].mean()-Y[:,k,1:].mean(),Y[:,k,4].mean()-Y[:,k,:4].mean()); b=np.array([d(X[r.integers(0,len(X),len(X))]) for _ in range(2000)]); a=d(X); l,h=np.percentile(b,[2.5,97.5],axis=0); out[n][t]=X[:,k].mean(0).tolist(); print(f"  {t:26s}",np.round(X[:,k].mean(0),2),f" first part against rest {a[0]:+.2f} [{l[0]:+.2f},{h[0]:+.2f}]  last part against rest {a[1]:+.2f} [{l[1]:+.2f},{h[1]:+.2f}]",flush=True)
    json.dump(out,open("human/pace.json","w"))
