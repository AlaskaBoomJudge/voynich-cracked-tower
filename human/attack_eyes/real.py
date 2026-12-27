from core import *
B={g:book(g) for g in GR}; ALL=[q for g in GR for q in B[g]]
RX={p["name"]:realx(p) for p,_ in ALL}
def run(n,P,X=None,kind="pairs",**k):
    o=[(page(p,X[p["name"]] if X else None,kind),c) for p,c in P if not X or X[p["name"]]]; o=[(q,c) for q,c in o if q]; show(n,[q[0] for q,_ in o],**k); return o
print("OWN RECOUNT, reading",os.environ.get("ATT_READ","ZL"))
for g in GR: run(g,B[g])
A=run("all",ALL); S=[q[0] for q,_ in A]; ids=np.unique([str(c) for _,c in A],return_inverse=True)[1]
show("all, whole sheets redrawn",S,cl=ids); show("all, no control subtracted",S,far=()); show("all, control 3-4 lines",S,far=(3,4)); show("all, control 7-9 lines",S,far=(7,8,9)); show("all, lines 1+2 above",S,down=(1,2)); show("all, lines 1+2+3 above",S,down=(1,2,3)); show("all, 2 above",S,down=(2,)); show("all, 3 above",S,down=(3,))
print("pairs at |offset|<=30, one line down, by group",{g:int(sum(q[0][1,5,1] for q,c in A if c[0]==g)) for g in GR})
v=np.array(S).sum(0); print("level by lines apart 1..9",np.round(100*v[1:,5,0]/v[1:,5,1],2))
H=np.array([q[1] for q,_ in A]); f=lambda h,d:(lambda t:100*t[...,0]/t[...,1])(h[...,d,:,:].sum(-3)); T=H.sum(0); r=np.random.default_rng(2); bs=np.array([f(H[i].sum(0),[1])-f(H[i].sum(0),[5,6,7,8,9]) for i in (r.integers(0,len(H),len(H)) for _ in range(500))])
print("curve, middles",EDG[:-1]+2); print("less control",np.round(f(T,[1])-f(T,[5,6,7,8,9]),2)); print("s.e.        ",np.round(bs.std(0),2))
Q=np.array([q[2] for q,_ in A])
for d in (2,3,4):
    t=Q[:,d]; m=lambda t:100*t[...,0]/t[...,1]; b=np.array([np.subtract(*m(t[r.integers(0,len(t),len(t))].sum(0))[::-1]) for _ in range(1000)]); print(d,"lines apart: across a paragraph break, inside one",np.round(m(t.sum(0)),2),"inside minus across",np.round(np.percentile(b,[2.5,50,97.5]),2),"pairs",t.sum(0)[:,1])
print("REAL INK POSITIONS")
for p,c in ALL: pass
al=sum(len(l) for p,_ in ALL for _,l in p["lines"]); mt=sum(np.isfinite(v).sum() for p,_ in ALL if RX[p["name"]] for v in RX[p["name"]]); print("matched words",mt,"of",al)
for g in GR:
    d=[];e=[]
    for p,_ in B[g]:
        if not RX[p["name"]]: continue
        s=signx(p["lines"]); pr=[(a,b) for a,b in zip(RX[p["name"]],s)]
        for (a,b),(a2,b2) in zip(pr,pr[1:]):
            q=(a2[None]-a[:,None])-(b2[None]-b[:,None]); t=abs(b2[None]-b[:,None])<=4; q=q[t]; d+=list(q[np.isfinite(q)])
    d=np.array(d); print(g,"words within 4 signs by counting: real offset misses by, median abs",round(np.median(abs(d)),1),"share over 4 signs",round((abs(d)>4).mean(),2),"over 10",round((abs(d)>10).mean(),2))
SX={}
for p,_ in ALL:
    if RX[p["name"]]: SX[p["name"]]=[np.where(np.isfinite(a),b,np.nan) for a,b in zip(RX[p["name"]],signx(p["lines"]))]
for g in GR: run(g+", ink",B[g],RX)
a=run("all, ink",ALL,RX); run("all, same words, counted signs",ALL,SX); s=[q[0] for q,_ in a]; show("all, ink, 1+2 above",s,down=(1,2)); show("all, ink, no control",s,far=()); h=np.array([q[1] for q,_ in a]).sum(0); print("ink curve less control",np.round(f(h,[1])-f(h,[5,6,7,8,9]),2))
print("OTHER LIKENESS MEASURES")
for k in ("same","near","edit"): run("all, "+k,ALL,None,k); run("all, ink, "+k,ALL,RX,k)
