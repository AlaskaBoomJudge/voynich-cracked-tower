from inner_power import *
def one(a):
    k,x,s=a
    if k=="v": f,h=x; return inner2([l[0] for p in voy(f,h) for l in p],300,s)
    return job(("plant",(x,30,2.5,0,"aabb"),s+1000))
if __name__=="__main__":
    J=[("v",(f,h),s) for f in("zl/ZL3b-n.txt","../../replication/IT2a-n.txt") for h in("1","23","2","3") for s in(1,2)]
    with ProcessPoolExecutor(10) as ex:
        for j,z in zip(J,ex.map(one,J)): print("Voynich",j[1],"z %.1f best at %d letters, setting %d"%z,flush=True)
        for h in("1","23"): z=np.array(list(ex.map(one,[("n",h,s) for s in range(150)]))); print("false alarms, shuffled Voynich scribe",h,"share>3.5 %.3f >4.5 %.3f max %.1f"%((z>3.5).mean(),(z>4.5).mean(),z.max()),flush=True)
