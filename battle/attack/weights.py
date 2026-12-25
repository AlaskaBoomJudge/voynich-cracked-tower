"""Re-scores the battle's own saved results (results.json: mean points per test) under other weights and other choices of tests. No new texts."""
from lib import *
if __name__=="__main__":
    Q=json.load(open(B/"results.json",encoding="utf8"))["rounds"]; RS=["A1","A2","B1","B2"]; X={n:np.mean([[Q[r][n]["points"][k] for k in ALL] for r in RS],axis=0) for n in C1}
    Xr={(n,r):np.array([Q[r][n]["points"][k] for k in ALL]) for n in C1 for r in RS}
    D,E,MK="Drift wheel","Echo wheel","Markelov"; g=np.random.default_rng(5); f=lambda P,w=None:float(total(P,w))
    print("as ranked",{n:round(f(X[n]),1) for n in C1})
    W=g.dirichlet(np.ones(7),20000); T_={n:100*W@np.array([X[n][i].mean() for i in KI]) for n in C1}
    names=C1; A_=np.array([T_[n] for n in names]); first=Counter(names[i] for i in A_.argmax(0)); print("random weights of the seven kinds, who is first:",{k:f"{v/200:.0f}%" for k,v in first.items()},"| drift above Markelov %.0f%%, echo above Markelov %.0f%%, any of our four above Markelov %.0f%%"%(100*np.mean(T_[D]>T_[MK]),100*np.mean(T_[E]>T_[MK]),100*np.mean(A_[2:6].max(0)>T_[MK])))
    def boot(a,b,rs=RS,N=4000,tests=None):
        d=np.mean([Xr[a,r]-Xr[b,r] for r in rs],axis=0); K=[[j for j in i if tests is None or ALL[j] in tests] for i in KI]; K=[k for k in K if k]
        v=np.mean([d[np.array(k)][g.integers(len(k),size=(N,len(k)))].mean(1) for k in K],axis=0)*100; return "gap %+.1f, ahead in %.1f%% (range %+.1f to %+.1f)"%(100*np.mean([d[k].mean() for k in K]),100*(v>0).mean(),*np.percentile(v,[2.5,97.5]))
    for a in (D,E,"Big wheel"): print(a,"against Markelov:",boot(a,MK))
    def both_(a,b,N=4000): # kinds redrawn too
        d=np.mean([Xr[a,r]-Xr[b,r] for r in RS],axis=0); v=[np.mean([g.choice(d[KI[k]],len(KI[k])).mean() for k in g.integers(7,size=7)]) for _ in range(N)]; return "%.1f%%"%(100*np.mean(np.array(v)>0))
    print("kinds redrawn as well as tests: drift above Markelov",both_(D,MK),"echo",both_(E,MK))
    print("\ndrop one test: gap drift - Markelov, echo - Markelov"); o=[]
    for j in range(len(ALL)):
        K=[[x for x in i if x!=j] for i in KI]; t=lambda n:100*np.mean([X[n][k].mean() for k in K]); o.append((t(D)-t(MK),t(E)-t(MK),ALL[j]))
    o.sort(); print("smallest",[(k,round(a,1),round(b,1)) for a,b,k in o[:4]],"largest",[(k,round(a,1),round(b,1)) for a,b,k in o[-3:]])
    his={"h2","word length","length spread","glyph order","hapax share","near repeat ×","repeated pairs ×","same word above ×","junction, bits","line edges, bits","p,f at paragraph start","island stability"}; tab=set(ONE)
    def sub(lab,ts): print(f"{lab:62s}"+"  ".join(f"{n[:19]} {100*np.mean([np.mean([X[n][ALL.index(k)] for k in v]) for v in ts if v]):.0f}" for n in (D,E,"Big wheel",MK,"Letter chain"))+"  | drift v Markelov: "+boot(D,MK,tests=set(sum(ts,[]))))
    S=[TESTS[i] for i in range(1,8)]; sub("all",S); sub("no table tests",[[k for k in v if k not in tab] for v in S]); sub("no table tests, no 'words known from learning sheets'",[[k for k in v if k not in tab|{"new_words"}] for v in S])
    sub("half weight his, half ours: his part",[[k for k in v if k in his] for v in S]); sub("  ours part",[[k for k in v if k not in his] for v in S]); sub("  ours part, no tables",[[k for k in v if k not in his|tab] for v in S])
    a=lambda n:np.mean([100*np.mean([np.mean([X[n][ALL.index(k)] for k in v]) for v in P if v]) for P in ([[k for k in v if k in his] for v in S],[[k for k in v if k not in his] for v in S])]); print("each source counts half:",{n:round(a(n),1) for n in C1})
    print("\nrounds alone:",{r:{n:round(f(Xr[n,r]),1) for n in (D,E,"Big wheel",MK)} for r in RS})
    Dz=json.load(open(B/"results.json",encoding="utf8")); 
    for lab,fn in (("pass or fail at 2",lambda z:float(abs(z)<2)),("pass or fail at 3",lambda z:float(abs(z)<3)),("0 at 3",lambda z:min(1,max(0,(3-abs(z))/2))),("0 at 8",lambda z:min(1,max(0,(8-abs(z))/7))),("0 at 15",lambda z:min(1,max(0,(15-abs(z))/14))),("1/(1+z2/4)",lambda z:1/(1+z*z/4))):
        print(f"other marks, from mean z: {lab:22s}",{n:round(float(np.mean([total(np.array([fn(Q[r][n]['z'][k]) for k in ALL])) for r in RS])),1) for n in C1})
