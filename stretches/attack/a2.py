"""Fresh runs, whole text only (main score), all 19 guides, 4 threads. Usage: a2.py seeds|ctl|weak|space"""
import sys,os; A=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(A,".."))
from st_run import *
def go(items,out,isl=6,top=4):
    out=os.path.join(A,out); done={json.loads(l)["name"] for l in open(out,encoding="utf8")} if os.path.exists(out) else set()
    for nm,s,hid,sd,isl in items:
        if nm in done: continue
        p=prep(s); own_=sum(own(t,Y) for _,t,Y,_ in p["pu"])/sum(sum(x.sum() for x in Y.C) for _,_,Y,_ in p["pu"])*1000; wh=S(p["h"],130); GG=guides(hid); R=solvemany([(wh,G,sd) for G in GG.values()],isl,30,threads=4); o=[]
        for (g,G),r in zip(GG.items(),R):
            q=[p["K"][w].split("_")[0]==G.names[j] for w,j in list(zip(wh.names,r[0][1]))[:100] if p["K"][w].split("_")[0] in set(G.names)]
            o.append((g,float(agree(r,4)[:100].mean()),1000*quad(wh,G,r[0][1])/sum(x.sum() for x in wh.C),bool(hid and TONGUE(hid[0])==TONGUE(g)),float(np.mean(q)) if q else 0))
        b=max(o,key=lambda x:x[1]); f=max(o,key=lambda x:x[2]); d=dict(name=nm,words=size(s),own=round(own_,1),best=round(b[1],3),guide=b[0],same=b[3],right=round(b[4],2),fit=round(f[2],1),fitguide=f[0],fitsame=f[3]); open(out,"a",encoding="utf8").write(json.dumps(d)+"\n"); print(d,flush=True)
def vjoin(ed,nm):
    """uncertain spaces (commas) closed instead of opened"""
    o=[]
    for i,l in enumerate(open(os.path.join(GD,"..",{"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}[ed]),encoding="latin-1")):
        m=re.match(r"<(f\w+)\.\d+\w*,(.)P\w>\s+(.*)",l)
        if not m or m[1] not in PG[nm]: continue
        s=re.sub(r"<.*?>","",m[3].replace("<->",".")); s=re.sub(r"\[(.*?):.*?\]",r"\1",s); s=re.sub(r"@\d+;","*",s); s=re.sub(r"[{}',]","",s); w=[odd.sq(y) for y in re.split(r"[.\s]+",s.strip()) if re.fullmatch(r"[a-z]+",y)]
        if w: o.append(((m[1],i),w))
    return o
if __name__=="__main__":
    w=sys.argv[1]; I=[]
    if w=="seeds":
        for sd in(3,11,12,13,14,15):
            for n in SZ:
                for e in VL: I.append((f"{n}|{e}|VOYNICH|seed {sd}",pages(stretch(e,n)),(),sd,6))
        for n in SZ:
            for e in VL: I.append((f"{n}|{e}|VOYNICH|24 searches",pages(stretch(e,n)),(),21,24))
    if w=="ctl": I=[(f"{nm}|{t}",s,(),31,6) for i in range(3) for n in SZ for nm,s,_,_ in controls(n,1,4,0,200+10*i) for t in("fresh",)]
    if w=="weak":
        for k in("classic_livy","classic_jerome","classic_celsus","classic_columella"):
            W=[x for _,z in tup(k) for x in z]
            for n,m in SZ.items():
                for i in range(2,6):
                    a=(len(W)-m)*i//5
                    if a<=0: continue
                    I.append((f"{n}|{k}|piece {i}",lines(W[a:a+m],250),(k,),41,6))
    if w=="space": I=[(f"{n}|{e}|VOYNICH spaces closed|{sd}",pages(vjoin(e,n)),(),sd,6) for sd in(3,11) for n in SZ for e in VL]
    go(I,f"a2_{w}.jsonl")
