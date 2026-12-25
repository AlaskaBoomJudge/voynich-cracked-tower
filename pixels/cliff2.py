from cliff import *
al=[w for _,L in P for l in L for w in l[0][1:-1]]; TOP=[{k:i for i,(k,_) in enumerate(Counter(parts(w)[j] for w in al).most_common(20))} for j in range(3)]
fr=[np.array([v/len(al) for _,v in Counter(parts(w)[j] for w in al).most_common(20)]) for j in range(3)]
class F(dict):
    def __missing__(s,w):
        v=np.zeros(60)
        for j,p in enumerate(parts(w)):
            i=TOP[j].get(p)
            if i is not None: v[20*j+i]=1
        v=60*v/np.sqrt(np.concatenate(fr)); s[w]=v; return v
f6=F(); sc=lambda Q,b=0:score(chunks(Q,c=f6),b)
if __name__=="__main__":
    keep={}
    for k in("page","drift","sheet","paragraph"):
        r=np.array([sc(fake(P,k)) for _ in range(10)]); keep[k]=r; print(f"{k:10s} median {np.median(r,0).round(3)[:4]} | cliff {r[:,2].round(2)} | fade {r[:,3].round(2)}",flush=True)
    t=(np.median(keep["page"][:,2])+np.median(keep["drift"][:,2]))/2; print("practice passed",(keep["page"][:,2]>t).sum()>=9 and (keep["drift"][:,2]<t).sum()>=9,"threshold",round(t,2))
    for n,s in(("all","12345"),("scribe 1","1"),("scribes 2+3","23")):
        r,b=sc([p for p in P if meta[p[0]].get("H","") in tuple(s)],500); print("VOYNICH",n,"cliff %.2f [%.2f, %.2f], fade %.2f [%.2f, %.2f], same page %.3f, over the turn %.3f, next chunk same paragraph %.3f, next paragraph %.3f"%(r[2],b[0,2],b[1,2],r[3],b[0,3],b[1,3],r[0],r[1],r[4],r[5]),flush=True)
