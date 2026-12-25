"""rebuild, check, bundle per lag, luck by several blocks"""
from cm import *
from multiprocessing import Pool
def job(a):
    n,L,F=a; T=Tx(L,F); P=inline(T,(1,2,3,4,5,6,8)); s=n+"\n"
    for mode in("250",):
        o=excess(T,P,mode)
        s+=f"  mean1-3 {np.mean([o[k,'m'][0] for k in(1,2,3)]):.2f} bundle {bundle(o):.2f} | far23 {(o[2,'far'][0]+o[3,'far'][0])/2:.2f}\n"
        for k in P: s+=f"  lag{k}: like {o[k,'m'][0]:5.2f}({o[k,'m'][1]:4.0f}) var {o[k,'v'][0]:6.2f}({o[k,'v'][1]:4.0f}) bundle {o[k,'v'][0]/o[k,'m'][0]:6.2f} cov-part {o[k,'cov'][0]/o[k,'m'][0]:6.2f} | not same: like {o[k,'m_diff'][0]:5.2f} var {o[k,'v_diff'][0]:6.2f} | >2 changes: like {o[k,'m_far2'][0]:5.2f}({o[k,'m_far2'][1]:3.0f}) var {o[k,'v_far2'][0]:6.2f}({o[k,'v_far2'][1]:3.0f}) | far {o[k,'far'][0]:5.2f}({o[k,'far'][1]:3.0f}) | extra same {o[k,'same'][0]:.2f} near {o[k,'near'][0]:.2f} | per var "+" ".join(f"{o[k,f'f{i}'][0]:.1f}" for i in range(6))+"\n"
    return s
if __name__=="__main__":
    J=[]
    for h in("23","1"):
        for e in("ZL","IT"):
            R=[r for x in h for r in voy(e,x)]; L=tolines(R); f=rd(f"texts4/Voynich_{e}_{h}~0~0.txt"); print("rebuilt",e,h,len(R),"same as file:",L==f, [ (i,a,b) for i,(a,b) in enumerate(zip(L,f)) if a!=b][:2]); J.append((f"VOYNICH {h} {e}",f,"V"))
            ends=collections.Counter()
            for a,b in zip(R,R[1:]):
                if a[3]!=b[3]: ends["inside a written line (drawing or unreadable word)" if a[2]==b[2] else "next line, same paragraph" if a[4]==b[4] else "new paragraph, same page" if a[1]==b[1] else "new page"]+=1
            print("   what their 'line ends' are:",dict(ends))
    for n in("selfcopy_1","selfcopy_2","naibbe"): J.append((n,rd(f"texts/{n}.txt"),"V"))
    with Pool(5) as p:
        for s in p.imap(job,J): print(s,flush=True)
