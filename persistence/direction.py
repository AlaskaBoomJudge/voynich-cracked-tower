"""Score the forward, backward and signed edit-frequency contests from the previous study."""
from bench import *
from contest import library,matches
from dataclasses import replace
def score(ws):
    pairs=matches(ws,core,'page')
    lib=library(ws,core);cs=[core(w.text) for w in ws]
    # Each simulated book supplies its own cross-hand dictionary, just as for the original.
    def test(i,j):
        a,b,c,d=cs[i-1],cs[i],cs[j-1],cs[j];h=ws[i].hand
        return (lib(h,a,b)+lib(h,c,d)-lib(h,a,d)-lib(h,c,b))[4:7]
    z=np.sign(np.round(np.stack([test(i,j) for i,j in pairs]),8))
    lib.cache_clear()
    return np.r_[len(z),np.sum(z!=0,axis=0),50+50*z.mean(0),100*(z>0).sum(0)/np.maximum(1,(z!=0).sum(0))]
def run(n=8):
    ws,edges,indices,lex=prepare()
    data=[('real',0,score(ws))]
    tags=['plain','word','parts','combined']
    for d in rawreps(n,tags):
        x=collect(d,indices,len(ws))
        data.append((d['mode'],d['r'],score([replace(w,text=t) for w,t in zip(ws,x)])))
        if d['mode']=='plain':print(d['r'],flush=True)
    with (ROOT/'direction.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow('mode draw contests nForward nBackward nSigned allForward allBackward allSigned decisiveForward decisiveBackward decisiveSigned'.split())
        for t,r,q in data:wr.writerow([t,r,*q])
    print('all then decisive, forward backward signed')
    for t in ['real',*tags]:
        a=np.stack([q[-6:] for tag,r,q in data if t==tag])
        print(t,a.mean(0).round(2),a.min(0).round(2),a.max(0).round(2))
if __name__=='__main__':run()
