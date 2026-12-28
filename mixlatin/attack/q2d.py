"""Fresh planted texts that can be read back without doubt (each ordinary Voynich word stands for at most one real word), through the builder's WHOLE pipeline: all three tests and his own pass rule"""
from q2 import *
def job(a):
    _,F,k,s,mix,c,i=a; Z=mx.base("ZL") if F=="ZL" else mx.jackdaw(i) if i%2 else mx.kestrel(i); L=plant(Z,k,s,mix,c,i); o=mx.score(L,zlib.crc32(str(a).encode())%10**9); ref=mx.memo("ref",lambda:mx.refs(mx.load())); j=mx.judge(o,ref); T=Counter(w for x in L for w,b in zip(x["w"],x["real"]) if b)
    return dict(n=a,p=[j[t]["p"] for t in("t1","t2","t3")],z=o["t1"]["z"],z2=o["t2"]["z"],late=theirs(L,(2,3),1,60)[1],top=T.most_common(1)[0][1]/sum(T.values()),types=len(T)/sum(T.values()))
if __name__=="__main__":
    from multiprocessing import Pool
    J=[("case",F,k,s,mix,c,40+2*r+(F!="ZL")*(k%2)) for r in range(1) for c in("u1","ucap20","u4","u8") for s,mix in((.25,"runs"),(.25,"lines"),(.5,"runs"),(.5,"lines")) for k in range(3) for F in("ZL","writers") if not(k==0 and s==.5) and not(s==.5 and F=="ZL")]
    with Pool(4) as P, open("mixlatin/attack/q2d.jsonl","w") as g:
        for o in P.imap_unordered(job,J): g.write(json.dumps(o)+"\n"); g.flush()
