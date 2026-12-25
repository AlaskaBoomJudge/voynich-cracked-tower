"""Step 5. fit: choose each repair's one strength on the fitting half (his 11 sheets), test: judge once on the test half."""
from variants import *
OPT={"space":[dict(space=1)],"space+keep":[dict(space=1,keep_joins=1)],
"pick":[dict(pick=k) for k in (3,10,30)],"pickjoin":[dict(space=1,pickjoin=k) for k in (3,10,30)],"pickjoin+keep":[dict(space=1,keep_joins=1,pickjoin=k) for k in (3,10,30)],
"window":[dict(window=k) for k in (5,10,20,40,80)],"avoid":[dict(avoid=k) for k in (.25,.5,.75,1)],"top":[dict(top=k) for k in (.2,.35,.5,.65,.8)]}
AIM={"pick":["join_kind"],"pickjoin":["join_kind"],"pickjoin+keep":["join_kind"],"space":["join_kind"],"space+keep":["join_kind"],"window":["near2_5","next_line","near6_20"],"avoid":["above"],"top":["top_pf"]}
h=sheets("home"); tr,te=h[0::2],h[1::2]; ex=T.words_of(tr[:1])
if __name__=="__main__":
    with ProcessPoolExecutor(2) as pool:
        if sys.argv[1]=="fit":
            lay=tr[1:]; ref=reference(tr); r,e=jk(lay,ref); best={}
            # joins: what one real sheet, the model page and the program's own sheets give (fitting half only)
            one=[outside([b],reference([x for x in tr if x is not b]))["join_kind"] for b in tr]; print("join likeness: one real sheet against the other 11: mean %.2f; model page %.2f"%(np.mean(one),one[0]))
            q=[]; 
            for i in range(6):
                t=vs.Scribe(ex,HIS,random.Random(i)).write(lay); q+=[outside([b],reference([x for x in t if x is not b]))["join_kind"] for b in t]
            print("one program sheet against its own other sheets: %.2f"%np.mean(q))
            for sh in (0,.5,1.33):
                t=[outside(vs.Scribe(ex,{**HIS,"bifolio_habit_shift":sh},random.Random(i)).write(lay),ref)["join_kind"] for i in range(8)]; print(f"  program with sheet shift {sh}: join likeness {np.mean(t):.2f}")
            for n,O in [("none",[{}])]+list(OPT.items()):
                if len(sys.argv)>2 and n not in sys.argv[2:]: continue
                for o in O:
                    t=table(r,e,runs(pool,"scribe",(ex,{**HIS,**o},"V",None),lay,ref,n=30,base=40000)); K=AIM.get(n,sum(AIM.values(),[])); s=sum(t[k][4]**2 for k in set(K)); a=sum(t[k][4]**2 for k in t if k not in KEYS)
                    print(n,o,"aim",round(s,1),{k:(round(t[k][0],2),round(t[k][2],2),round(t[k][4],1)) for k in dict.fromkeys(K)},"| his 19 sum",round(a,1),"| outside sum",round(sum(t[k][4]**2 for k in KEYS),1),flush=True)
                    if n!="none" and (n not in best or s<best[n][0]): best[n]=(s,o)
            f=HERE/"repairs.json"; old=json.load(open(f)) if f.exists() else {}; old.update({k:v[1] for k,v in best.items()}); json.dump(old,open(f,"w"))
        else:
            B=json.load(open(HERE/"repairs.json")); ref=reference(tr); r,e=jk(te,ref); C={}
            allin={}; [allin.update(o) for n,o in B.items() if n!="pick"]
            for n,o in [("none",{})]+list(B.items())+[("window+avoid+top",allin)]:
                C[n]=table(r,e,runs(pool,"scribe",(ex,{**HIS,**o},"V",None),te,ref)); print(n,o,"\n   ",summary(C[n]),flush=True)
            show(C); save("repairs",C)
