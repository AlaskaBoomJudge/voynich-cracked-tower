"""Second score: do left and right row heights share their irregularities? python heights.py practice | score"""
from rows import *
from scipy.stats import spearmanr
import sys
def res(r,side):
    y=np.array([u[side] for u in r]);k=np.array([u['row'] for u in r],float)
    pit=np.median(np.diff(y)/np.diff(k)); return (y-np.polyval(np.polyfit(k,y,1),k))/pit
def pool(P,Q):
    out=[]
    for r in runs(Q,4):
        a,b=res(r,'yl'),res(r,'yr')
        d=np.array([u['yr']-u['yl'] for u in r]); pit=np.median(np.diff([u['yl'] for u in r])/np.diff([u['row'] for u in r]))
        if pit>10: out.append((r[0]['page'],P[r[0]['page']]['hand'],a,b,(d-d.mean())/pit))
    return out
def link(R): return spearmanr(np.concatenate([r[2] for r in R]),np.concatenate([r[3] for r in R]))[0]
if __name__=='__main__':
    P=load('IT');Q=[q for q in broken(P) if P[q['page']]['sec']=='H'];real=pool(P,Q);rng=np.random.default_rng(3)
    if sys.argv[1]=='practice':
        gaps=[q['gap'] for q in Q if q['gap']<350]; n={h:sorted(len(r[2]) for r in real if (r[1]=='1')==(h=='1')) for h in ('1','23')}
        print('real runs on plant pages: rows per run',n)
        X=[];Y=[];Z=[]
        big={'1':[],'23':[]}
        for _ in range(12):
            for r in pool(P,cuts(P,rng,gaps)):
                if r[1] in '123': big['1' if r[1]=='1' else '23'].append(r)
        for _ in range(500):
            A=[];B=[]
            for h in n:
                for m in n[h]:
                    for t in range(200):
                        r=big[h][rng.integers(len(big[h]))]
                        if len(r[2])>=m: break
                    else: continue
                    s=rng.integers(len(r[2])-m+1); A.append((0,0,r[2][s:s+m],r[3][s:s+m]))
                    q=big[h][rng.integers(len(big[h]))]
                    while len(q[2])<m or q[0]==r[0]: q=big[h][rng.integers(len(big[h]))]
                    s2=rng.integers(len(q[2])-m+1); B.append((0,0,r[2][s:s+m],q[3][s2:s2+m]))
            X.append(link(A));Y.append(link(B))
        cut=np.quantile(Y,.95); print('cut lines',np.quantile(X,[.05,.5,.95]).round(3),'blocks',np.quantile(Y,[.05,.5,.95]).round(3),'cut',cut.round(3),'power',np.mean(np.array(X)>cut))
        print('wander of right against left in cut lines, in rows',np.percentile([r[4].std() for h in big for r in big[h]],[10,50,90]).round(3))
    else:
        for c in ('IT','ZL'):
            P=load(c);Q=[q for q in broken(P) if P[q['page']]['sec']=='H'];real=pool(P,Q)
            for h in ('12345','1','2','3','5','23'):
                R=[r for r in real if r[1] in h]
                if len(R)>3:
                    sh=sorted({P[r[0]]['sheet'] for r in R}); bs=[]
                    for _ in range(1000):
                        pick=rng.choice(sh,len(sh)); bs.append(link([r for s in pick for r in R if P[r[0]]['sheet']==s]))
                    print(c,h,'runs',len(R),'rows',sum(len(r[2]) for r in R),'link',round(link(R),3),np.quantile(bs,[.025,.975]).round(3),'wander',np.percentile([r[4].std() for r in R],[10,50,90]).round(3))
