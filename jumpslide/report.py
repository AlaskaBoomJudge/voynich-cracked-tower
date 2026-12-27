import sys; sys.path[:0]=["jumpslide"]
from run import *
R=pickle.load(open("jumpslide/known.pkl","rb")); n=max(len(x) for x in R.values())
J=["jump turn","jump fold","jump next","jump far1"]; U=["u page","u side","u leaf","u sheet"]
print(f"KNOWN TEXTS, {n} of each. Share of runs with p <= .05 per single test (one-sided). const = share of the likeness inside a page that does not fade (median, 5-piece cut)")
print(f"{'':34s}likeness x1000 page/turn/sheet | T1 jump: front>back fold next other | T2 fade p<=.05, const | T3 page side leaf sheet | T4 inside border-mid together | corrected T1 T2 T3 T4")
med=lambda v:np.nanmedian(v)
for l,x in R.items():
    r=[y for _,y in x]; s=lambda k:np.mean([y[k][1]<=.05 for y in r]); c=lambda k:np.nanmean([y["C"].get(k,np.nan) for y in r])*1e3
    print(f"{l:34s}{c('page'):5.1f}{c('turn'):5.1f}{c('cross'):5.1f} |"+"".join(f"{s(k):5.2f}" for k in J)+f" |{np.mean([y['fade5']['p']<=.05 for y in r]):5.2f}{med([y['fade5']['const'] for y in r]):5.2f} |"+"".join(f"{s(k):5.2f}" for k in U)+" |"+"".join(f"{s(k):5.2f}" for k in("t4 inside","t4 border-mid","t4 together"))+" |"+"".join(f"{np.mean([y['head'][k]<=.05 for y in r]):5.2f}" for k in("T1","T2","T3","T4")))
# telling keys from copying with tests 2 and 4
def vec(y):
    v=[]
    for K in(4,5,6): f=y[f"fade{K}"]; m=max(np.mean(f["c"]),1e-4); v+=[np.clip(f["z"],-4,8),np.clip(f["stat"]/m,-2,3),np.nan_to_num(f["const"],nan=.5)]
    return np.array(v+[y["t4 inside"][0],y["t4 together"][0],y["t4 border"][0],y["t4 border-mid"][0]])
NF=9
def lda(X,y,Z):
    mu=X.mean(0); sd=X.std(0)+1e-9; X=(X-mu)/sd; Z=(Z-mu)/sd; a,b_=X[y==1],X[y==0]; W=(np.cov(a.T)+np.cov(b_.T))/2+.1*np.eye(X.shape[1]); w=np.linalg.solve(W,a.mean(0)-b_.mean(0)); return (Z-(a.mean(0)+b_.mean(0))/2)@w
def cv(A,B,cols):
    """balanced right share; each kind weighs the same; the tenth of the runs (books / seeds) left out in turn"""
    X=[];y=[];f=[];w=[]
    for t,Ls in((1,A),(0,B)):
        for l in Ls:
            for k,r in R[l]: X.append(vec(r)[cols]); y.append(t); f.append(k%17); w.append(l)
    X=np.array(X);y=np.array(y);f=np.array(f);w=np.array(w); s=np.zeros(len(y))
    for q in range(17): s[f==q]=lda(X[f!=q],y[f!=q],X[f==q])
    h=(s>0)==(y==1); return (h[y==1].mean()+h[y==0].mean())/2,{l:h[w==l].mean() for l in list(A)+list(B)}
a=slice(0,None); two=slice(0,NF); fo=slice(NF,None)
key=lambda s:[f"a key per {u}, {s}" for u in("page","side","sheet")]; cop=lambda s:[f"c copy {x}, {s}" for x in("page","carry","fresh")]
print("\nKEY (a) AGAINST COPYING (c): share right, 50% = guessing")
for nm,A,B in(("weak",key("weak"),cop("weak")),("matched",key("matched"),cop("matched")),("strong keys, matched copying",key("strong"),cop("matched")),("all strengths",sum([key(s) for s in("weak","matched","strong","whole new table")],[]),cop("weak")+cop("matched"))):
    o=[cv(A,B,c) for c in(two,fo,a)]; print(f"{nm:30s} test 2 {o[0][0]:.2f}  test 4 {o[1][0]:.2f}  both {o[2][0]:.2f}  |",{k.split(' ',1)[1]:round(float(v),2) for k,v in o[2][1].items()})
for B in cop("matched")+["c copy page, weak","c list per page","d drift, slow","d drift, one page","d drift, fast","e subject per page","e subject per sheet","g list per sheet + copying","b one table"]:
    print(f"   matched page/side/sheet key against {B:28s}"+"  ".join(f"{cv([k],[B],a)[0]:.2f}" for k in key("matched")))
print(f"   {'key per sheet + fast drift against list per sheet + copying':64s}{cv(['g key per sheet + fast drift'],['g list per sheet + copying'],a)[0]:.2f}")
print("   key per sheet + fast drift against copy fresh, matched / carry",*(f"{cv(['g key per sheet + fast drift'],[x],a)[0]:.2f}" for x in("c copy fresh, matched","c copy carry, matched")))
print("which unit? largest likeness step picked (matched keys), test 3:")
for u in("page","side","sheet"): print("  ",u,Counter(min(U,key=lambda k:(r[k][1],-r[k][0]))[2:] for _,r in R[f"a key per {u}, matched"]))
if os.path.exists("jumpslide/voynich.pkl"):
    V=pickle.load(open("jumpslide/voynich.pkl","rb"))
    for (s,use),o in V.items():
        print(f"\nVOYNICH {s}, {use}"); print("  likeness x1000",{k:round(float(v)*1e3,2) for k,v in o["C"].items()})
        print("  T1",{k[5:]:(round(float(o[k][0])*1e3,2),round(o[k][1],4)) for k in o if k.startswith("jump")})
        for K in(4,5,6): f=o[f"fade{K}"]; print(f"  T2 {K} pieces: by distance",(f["c"]*1e3).round(2),f"fade p {f['p']:.4f}, constant share {f['const']:.2f}",f"range {f['ci'].round(2)}" if "ci" in f else "",f"steady {f['A']*1e3:.2f} fading {f['F']*1e3:.2f} rho {f['rho']}")
        print("  T3",{k[2:]:(round(float(o[k][0])*1e3,2),round(o[k][1],4)) for k in o if k.startswith("u ")}); print("  T4",{k[3:]:(round(float(o[k][0]),2),round(o[k][1],4)) for k in o if k.startswith("t4")}); print("  corrected",{k:round(v,4) for k,v in o["head"].items()})
        print("  pages with p<=.02 for one sudden spot (page, after which line, sum z2, p)",[(a_,b_,round(c,1),round(d,3)) for a_,b_,c,d in o["hits"] if d<=.02],"of",len(o["hits"]))
    print("\nWhere does the Voynich fall? (trained on known texts, + = key)")
    for nm,A,B in(("matched",key("matched"),cop("matched")),("mixtures",['g key per sheet + fast drift'],['g list per sheet + copying'])):
        for c,cn in((two,"test 2"),(fo,"test 4"),(a,"both")):
            X=np.array([vec(r)[c] for l in A+B for _,r in R[l]]); y=np.array([int(l in A) for l in A+B for _ in R[l]]); print("  ",nm,cn,{s:round(float(lda(X,y,vec(V[s,"both"])[c][None])[0]),2) for s in("ZL","IT")},"known: key %.2f copying %.2f"%(np.median(lda(X,y,X[y==1])),np.median(lda(X,y,X[y==0]))))
