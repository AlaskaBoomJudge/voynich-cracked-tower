"""Astra 78: gallows + sh + o only on 106/113? Own count, own shuffles."""
import sys,re,json; sys.path.insert(0,"order"); import numpy as np; from collections import Counter,defaultdict
j=json.load(open("tinyai/zl.json")); PR=[(103,116),(104,115),(105,114),(106,113),(107,112),(108,111)]; sh={x:i for i,p in enumerate(PR) for x in p}
W=[]
for n,L in j["PG"]:
    m=re.match(r"f(\d+)",n); f=int(m[1]) if m else 0
    if f in sh:
        for i,(ws,t,e) in enumerate(L):
            for q,w in enumerate(ws):
                w="".join(w); W.append((sh[f],f,n,bool(t) and q==0,q==0,w))
print(len(W),"words; name =",[f"{a}/{b}" for a,b in PR]); rng=np.random.default_rng(1)
def row(name,f,base=lambda w:True,where=lambda x:True):
    c=Counter();b=Counter()
    for x in W:
        if where(x) and base(x[5]): b[x[0]]+=1; c[x[0]]+=bool(f(x[5]))
    print(f"{name:40s}"," ".join(f"{c[i]:4d}/{b[i]:<5d}{100*c[i]/max(1,b[i]):4.0f}%" for i in range(6)))
G="[ktpfTKPF]"
row("plain gallows + sh + o",lambda w:re.match("[ktpf]So",w)); row("  same, paragraph openers",lambda w:re.match("[ktpf]So",w),where=lambda x:x[3])
row("gallows + sh + e",lambda w:re.match("[ktpf]Se",w)); row("gallows + ch + o",lambda w:re.match("[ktpf]Co",w)); row("gallows + ch + e",lambda w:re.match("[ktpf]Ce",w))
row("of sh+e/o anywhere, share o",lambda w:"So" in w,lambda w:re.search("S[eo]",w)); row("of ch+e/o anywhere, share o",lambda w:"Co" in w,lambda w:re.search("C[eo]",w))
row("  same, not after a gallows start",lambda w:"So" in w,lambda w:re.search("S[eo]",w) and not re.match("[ktpf]",w)); row("starts sh, share sho",lambda w:w[:2]=="So",lambda w:w[0]=="S" if w else False)
row("paragraph openers in all",lambda w:1,where=lambda x:x[3])
# search: every 'first class + sign + sign' opening used >=8 times, on one sheet only. Null 1: words dealt among sheets keeping first sign class, opener or not, length. Null 2: leaves re-paired (exact, 10395).
def pats(ws):
    P=defaultdict(list)
    for i,w in enumerate(ws):
        for cl,rx in (("G","[ktpf]"),("any1",".")):
            if len(w)>=3 and re.match(rx,w): P[(cl if cl=="G" else w[0],w[1:3])].append(i)
        if len(w)>=2: P[("two",w[:2])].append(i)
    return {k:np.array(v) for k,v in P.items() if len(v)>=8}
ws=[x[5] for x in W]; P=pats(ws); s=np.array([x[0] for x in W]); lf=np.array([x[1] for x in W])
def hits(s): return [(k,len(v),int(s[v[0]])) for k,v in P.items() if (s[v]==s[v[0]]).all()]
print("openings tried",len(P),"on one sheet only:",hits(s))
def big(v,s): return max(np.bincount(s[v],minlength=6)/np.bincount(s,minlength=6))/ (len(v)/len(s))
key=defaultdict(list)
for i,x in enumerate(W): key[(x[3],x[4],min(len(x[5]),8))].append(i)
T=("G","So"); n1=0;nT=0;N=1000
for _ in range(N):
    z=s.copy()
    for v in key.values(): v=np.array(v); z[v]=s[rng.permutation(v)]
    h=hits(z); n1+=bool(h); nT+=any(k==T for k,*_ in h)
print(f"words dealt among sheets (place, length kept): any one-sheet opening {n1}/{N}; this one {nT}/{N}")
# leaves kept whole: how clumped are openings by LEAF?
v=P[T]; print("by leaf",Counter(lf[v].tolist()),"by page",Counter(W[i][2] for i in v))
# the sheet's own lean: after sh, how often o rather than e, in words that do NOT start with a gallows; then what that predicts after a gallows
from scipy.stats import binom
print("\nplain gallows + sh + (e or o):"); PO=[1.];tot=0
for i in range(6):
    o=[x for x in W if x[0]==i]; a=[x for x in o if re.search("S[eo]",x[5]) and not re.match("[ktpf]",x[5])]; r=(sum("So" in x[5] for x in a)+.5)/(len(a)+1); g=[x for x in o if re.match("[ktpf]S[eo]",x[5])]; k=sum(x[5][2]=="o" for x in g)
    print(f"  {PR[i][0]}/{PR[i][1]} lean to o {r:.2f}, after gallows {k} of {len(g)}, expected {r*len(g):.1f}, chance of this many or more {binom.sf(k-1,len(g),r):.3f}, this few or fewer {binom.cdf(k,len(g),r):.3f}")
for x in (106,113):
    a=[w for w in W if w[1]==x and re.search("S[eo]",w[5]) and not re.match("[ktpf]",w[5])]; print("  leaf",x,"lean",round(np.mean(["So" in w[5] for w in a]),2),len(a))
R=[]; L=[]
for i in range(6):
    o=[x for x in W if x[0]==i]; a=[x for x in o if re.search("S[eo]",x[5]) and not re.match("[ktpf]",x[5])]; R.append((sum("So" in x[5] for x in a)+.5)/(len(a)+1)); L.append(sum(bool(re.match("[ktpf]S[eo]",x[5])) for x in o))
d=rng.binomial(L,R,(200000,6)); print("  chance that 106/113 has 9+ and no other sheet any, given each sheet's lean:",np.mean((d[:,3]>=9)&(d.sum(1)==d[:,3])),"| any sheet alone with 8+:",np.mean(((d>=8)&(d.sum(1,keepdims=True)==d)).any(1)))
