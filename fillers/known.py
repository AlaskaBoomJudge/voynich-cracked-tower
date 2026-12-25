from fill import *
N=9000
def plant(w,kind,r):
    """returns rows and the set of (line, place) that are fillers"""
    al=sorted(set("".join(w))); L=[]; F=set(); dum=["".join(r.choice(al) for _ in range(r.randint(3,6))) for _ in range(5)]; it=iter(w); pick=lambda:r.choice(w); run=0
    try:
        while True:
            l=[];li=len(L)
            def put(x,f=False):
                if f: F.add((li,len(l)))
                l.append(x)
            while len(l)<9:
                k=len(l)
                if kind==1 and k==0 or kind==2 and k==8 or kind==3 and k%2==1 or kind==4 and (run+k)%3==2: put(pick(),True); continue
                x=next(it); put("0123456"[r.randrange(7)]+x if kind==8 else x)
                if len(l)<9 and kind==5 and r.random()<.43: put("7"+pick(),True)
                if len(l)<9 and kind==6 and r.random()<.54: i=r.randrange(len(x)); put(x[:i]+r.choice(al)+x[i+1:],True)
                if len(l)<9 and kind==7 and r.random()<.54: put(r.choice(dum),True)
            run+=len(l) if kind==4 else 0
            L.append(l)
    except StopIteration: pass
    return [(i//25 if kind!=4 else 0,i%25>0,l) for i,l in enumerate(L)],F
K=["untouched","1 line first","2 line last","3 every 2nd","4 every 3rd","5 marked sign","6 variant of last word","7 five dummies","8 dummy first sign"]
def job(a):
    n,f,kind=a; w=controls.words(f)[:N]; rng=np.random.default_rng(kind+7); rows,F=plant(w,kind,random.Random(kind)); t=T(rows); w0=plant(w,0,random.Random(0))[0]; full=order(T(w0).w,T(w0).piece,T(w0).line,rng,10)
    base,tab=table(t,False,rng); fill=np.array([(l,p) in F for l,p in zip(t.line,t.pos)]); R=rules(t,False); pas=lambda k,v:(v[1]-base if 'commonest' in k or k.startswith('word ') else min(v[0],v[1]-base)); D=sorted(((k,(pas(k,v),v[1])) for k,v in tab.items() if R[k][0]!='merge'),key=lambda x:-x[1][0])[:3]; top=D+sorted(((k,(pas(k,v),v[1])) for k,v in tab.items() if R[k][0]=='merge'),key=lambda x:-x[1][0])[:1]
    def ov(k):
        if kind==8: return 1. if k=="drop first sign" else 0.
        kd,m=R[k]
        if kd=="merge" or not fill.any(): return 0.
        m=m if kd=="token" else m[t.w]; return 2*(m&fill).sum()/(m.sum()+fill.sum())
    a0,a1,b0,b1,bz,got,keep=greedy(t,False,rng); d=~keep; go=2*(d&fill).sum()/max(1,d.sum()+fill.sum())
    B=" ".join(f"{i}{j}:{bridge(t,rng,i,j)[0]:+.2f}" for i in(0,1) for j in(0,1)); se=bridge(t,rng,0,0)[1]
    return f"{n:8s}{K[kind]:24s} order {base:.3f} (book without fillers {full:.3f}) | best rules "+"; ".join(f"{k} gain {v[0]:+.3f} -> {v[1]:.3f} [{ov(k):.2f}]" for k,v in top)+f" | combination, unseen half {b0:.3f} -> {b1:.3f} (chance {bz:.3f}) overlap {go:.2f} {got} | bridge first/last skipped {B} (se {se:.2f})"
if __name__=="__main__":
    J=[(n,f,k) for k in range(9) for n,f in(("Pliny","data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"),("Italian","data__voynich-units__italian__26166.txt"),("German","lm_german.txt"))]
    with Pool(8) as p:
        for x in p.imap(job,J): print(x,flush=True)
