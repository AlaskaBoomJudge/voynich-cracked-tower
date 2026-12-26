"""Can this design learn to copy, and can the Latin twin learn a first-line habit, when the text has one?"""
import sys; sys.path[:0]=["mind","mind/attack"]; from copytest import *; import probes
import json; A="../mind/attack/"; M="../../mind/attack/m/"; has=lambda n:os.path.exists(f"mind/attack/m/{n}.pt")
def real(g,te):   # real Voynich pages, rewritten in this model's sign numbers
    j=json.load(open("tinyai/zl.json")); P=[]
    for n,L in j["PG"]:
        s=[];W=[]
        for i,(l,t,e) in enumerate(L):
            for q,w in enumerate(l): a=len(s); s+=list(w)+["=" if e and q==len(l)-1 else "\n" if q==len(l)-1 else " "]; W.append((i,q,w,a,len(s)))
        if s and n in te: P.append((n,[c if c in g.ix else "?" for c in s],W))
    g.P=P

for t in("heavy","light"):
    if not has(f"{t}_all_f0_s1"): continue
    g,m=load(A+t,M+f"{t}_all_f0_s1"); fd=g.folds(); te={a for a in fd if fd[a]==0}; tr=json.load(open(f"mind/attack/{t}_truth.json")); z=np.load(f"mind/attack/m/{t}_all_f0_s1.npz"); c=[[],[]]
    zz=np.load(f"mind/attack/m/{t}_line_f0_s1.npz") if has(f"{t}_line_f0_s1") else None; d=[[],[]]
    for n,s,WW in g.P:
        if n in te:
            for w,p in zip(WW,tr[n]): c[p].append((z[n][w[3]:w[4]].sum(),w[4]-w[3])); zz is not None and d[p].append((zz[n][w[3]:w[4]].sum(),w[4]-w[3]))
    f=lambda q:np.array(q)[:,0].sum()/np.array(q)[:,1].sum(); print("==",t,"bits per sign on untouched words %.2f, on planted copies %.2f"%(f(c[0]),f(c[1])),("; line-only model: %.2f, %.2f"%(f(d[0]),f(d[1]))) if zz is not None else "")
    real(g,te)
    for n,gap in((10,0),(30,0),(10,20)): show(f"{t}-taught, real pages: {n} words, {gap}",[test(g,m,te,n=n,gap=gap,per=8)])
if has("latintop_all_f0_s1"):
    g,m=load(A+"latintop",M+"latintop_all_f0_s1"); r=probes.study("latintop","",0,(g,m)); print("== Latin with a planted first-line habit"); [print("  ",k,np.round(v,3)) for k,v in r.items() if k[0] in("as is","= hidden") and "class" not in k[1]]
