from base import *
iso=np.load("tinyai/dig/iso.npy"); rng=np.random.default_rng(2)
pl=np.array([place(d) for d in D]); top=np.array([d["top"] for d in D]); pend=np.array([d["pend"] for d in D]); w=[d["w"] for d in D]; ln=np.array([len(x) for x in w])
clean=np.array([not d["odd"] and not d["alt"] and not d["comma"] for d in D]); gapa=np.array([d["gapa"] for d in D])
sheets=np.unique([str(d["sh"]) for d in D],return_inverse=True)[1]
def boot(f,N=300):
    ns=sheets.max()+1; v=[]
    by=[np.where(sheets==s)[0] for s in range(ns)]
    for _ in range(N): v.append(f(np.concatenate([by[s] for s in rng.integers(ns,size=ns)])))
    return np.nanpercentile(v,[2.5,97.5]).round(3)
print("clean words: bits per sign")
for g in("mid","last-1","last","first","second"):
    for t in(0,1): q=clean&(pl==g)&(top==t); print(f"  {g:7s} top={t} n={q.sum()} raw {y[q].mean():.2f} length {ln[q].mean():.2f} chain alone {iso[q].mean():.2f}")
gp=clean&gapa; print("  before a drawing gap, n",gp.sum(),"raw",y[gp].mean().round(2),"chain",iso[gp].mean().round(2),"length",ln[gp].mean().round(2))
B=[d["b"] for d in D]
print("where in the word is the extra surprise? words of the same length, last minus middle (bits)")
for L in range(2,8):
    a=[B[r] for r in np.where(clean&(pl=="last")&(ln==L))[0]]; m=[B[r] for r in np.where(clean&(pl=="mid")&(ln==L))[0]]; print("  length",L,len(a),len(m),"by sign, then word end:",(np.mean(a,0)-np.mean(m,0)).round(2),"sum",round(np.sum(a,1).mean()-np.sum(m,1).mean(),2))
# matched for length: gap; then + final sign; then + whole word
def gap(rows,key,v=y):
    A=defaultdict(list);M=defaultdict(list)
    for r in rows:
        if not clean[r]: continue
        if pl[r]=="last": A[key(r)].append(v[r])
        elif pl[r]=="mid": M[key(r)].append(v[r])
    k=[x for x in A if x in M]; n=sum(len(A[x]) for x in k); return sum(sum(A[x])-len(A[x])*np.mean(M[x]) for x in k)/n,n,sum(map(len,A.values()))
al=np.arange(len(D)); st=[d["L"] for d in D]
KEY={"nothing":lambda r:0,"style, top":lambda r:(st[r],top[r]),"+ length":lambda r:(st[r],top[r],ln[r]),"+ length + final sign":lambda r:(st[r],top[r],ln[r],w[r][-1]),"+ length + final two signs":lambda r:(st[r],top[r],ln[r],w[r][-2:]),"+ length + first sign":lambda r:(st[r],top[r],ln[r],w[r][0]),"+ whole word":lambda r:(st[r],w[r])}
print("last minus middle, bits per sign, with the named things held equal (sheet range 95%)")
for k,f in KEY.items(): g=gap(al,f); print(f"  {k:28s} {g[0]:+.3f} {boot(lambda s:gap(s,f)[0],100)}  uses {g[1]} of {g[2]} last words")
for t in(1,0): print("   paragraph top" if t else "   other lines",{k:round(gap(al[top==t],f)[0],3) for k,f in KEY.items()})
print("plain counts: final sign, share of words (clean): middle | last-1 | last | last in top line | before drawing gap")
g=lambda q:Counter(w[r][-1] for r in np.where(clean&q)[0])
C=[g(pl=="mid"),g(pl=="last-1"),g(pl=="last"),g((pl=="last")&top),g(gapa&(pl!="last"))]
for s in "ynlrmosdageikt": print("  ",un(s),[f"{100*c[s]/sum(c.values()):.1f}" for c in C])
els=np.array([d["els"] for d in D]); q=lambda x:(els[clean&x]==0).mean().round(3)
print("words found on no other sheet: mid",q(pl=="mid"),"last-1",q(pl=="last-1"),"last",q(pl=="last"),"last without m/g",q((pl=="last")&np.array([x[-1] not in "mg" for x in w])),"before gap",q(gapa&(pl!="last")),"; at length 5: mid",q((pl=="mid")&(ln==5)),"last",q((pl=="last")&(ln==5)))
# odd last words with m: is the m a stand-in? replace m by candidates and see if the word is known elsewhere
print("words ending in m not known without line ends: share known in mid-line on other sheets after swapping m")
mid=defaultdict(set)
for r in np.where(pl!="last")[0]: mid[w[r]].add(D[r]["sh"])
kn=lambda z,sh:len(mid.get(z,set())-{sh})>0
W=[(w[r],D[r]["sh"]) for r in np.where(clean&(pl=="last")&(ln>=3))[0]]
M=[x for x in W if x[0][-1]=="m"]; print("  n",len(M),{un(c) if c else "drop":round(np.mean([kn(a[:-1]+c,s) for a,s in M]),2) for c in["m","l","r","n","y","iin","s","d","o",""]})
for e in "lr": Z=[x for x in W if x[0][-1]==e]; print("  control: last words in",e,len(Z),{un(c):round(np.mean([kn(a[:-1]+c,s) for a,s in Z]),2) for c in["m","l","r","n","y","iin","s","d","o"]})
