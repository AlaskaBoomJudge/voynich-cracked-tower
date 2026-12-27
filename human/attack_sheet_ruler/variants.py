import sys,glob; sys.path.insert(0,"human/attack_sheet_ruler")
from ruler import *
g=lambda a,b:(a-b+90)%180-90
F=sorted(glob.glob("human/attack_sheet_ruler/made_cache/made_*.npz")); R=[]
for f in F:
    c,al,W,t,s=f[:-4].split("made_")[-1].rsplit("_",4); q=np.load(f); R.append((c,int(al),W,s,{k:q[k] for k in ("H","eth","ew")}))
L=np.log(LE[1:]); 
def harm(v): z=(v*np.exp(2j*np.radians(TH))).mean(); return np.degrees(np.angle(-z))/2%180
def H(r): h=r["H"].sum(0); return h/h.sum(1,keepdims=True)
def qs(lo,hi):
    def f(r):
        c=np.cumsum(H(r),1); return harm(np.array([np.interp(hi,x,L)-np.interp(lo,x,L) for x in c]))
    return f
def peak(w):
    def f(r):
        h=H(r); c=np.convolve(np.ones(w),np.ones(1)); return harm(-np.array([np.convolve(x,np.ones(w),"valid").max() for x in h]))
    return f
def hi(q):
    def f(r): c=np.cumsum(H(r),1); return harm(np.array([np.exp(np.interp(q,x,L)) for x in c]))
    return f
def lin(lo,hi):
    def f(r): c=np.cumsum(H(r),1); return harm(np.array([np.exp(np.interp(hi,x,L))**2-np.exp(np.interp(lo,x,L))**2 for x in c]))
    return f
V={"sd":lambda r:chord_angle(r["H"])[0],**{f"q{a}-{b}":qs(a/100,b/100) for a,b in ((20,80),(10,60),(10,70),(20,60),(30,70),(20,50),(10,50))},"peak6":peak(6),"peak10":peak(10),**{f"hi{q}":hi(q/100) for q in (60,70,80)},"sq20-60":lin(.2,.6),"sq20-80":lin(.2,.8),"edge20":lambda r:edge_angle(r["eth"],r["ew"])[0],"edge12":lambda r:edge_angle(r["eth"],r["ew"],half=12)[0],"edge8dirs":lambda r:edge_angle(r["eth"],r["ew"],cen=np.arange(0,180,22.5),half=11.25)[0]}
for n,f in V.items():
    e=[(r[0],r[1],g(f(r[4]),r[1])) for r in R]; p=np.array([x[2] for x in e if x[0]=="plain" and 25<=x[1]<=70]); al=np.array([x[2] for x in e if 25<=x[1]<=70]); print(f"{n:10s} mean err {al.mean():+6.1f} sd {al.std():5.1f}; plain sd {p.std():.1f} |",*[f"{a}:{np.mean([x[2] for x in e if x[0]=='plain' and x[1]==a]):+.0f}" for a in (10,25,35,45,55,70)],"|",*[f"{c[:9]} {np.mean([x[2] for x in e if x[0]==c]):+.0f}" for c in sorted({x[0] for x in e})])
