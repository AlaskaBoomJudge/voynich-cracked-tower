"""After seeing the result: where does the right piece start clearly above or below the level of the left piece?"""
from rows import *
def off(P,Q):
    out={}
    for r in runs(Q,3):
        k=[u['row'] for u in r];pit=np.median(np.diff([u['yl'] for u in r])/np.diff(k)); sl=[]
        for u in r:   # slope of the left pieces, middle value, whole run
            w=[x for x in u['A'] if x and x[2]]
            if len(w)>1 and w[-1][0]-w[0][0]>100: sl.append((w[-1][2]-w[0][2])/((w[-1][0]+w[-1][1]-w[0][0]-w[0][1])/2))
        if len(sl)<2 or pit<15: continue
        d=[(u['yr']-u['yl']-np.median(sl)*((u['xr']-u['xl'])+100))/pit for u in r]
        out[(r[0]['page'],P[r[0]['page']]['rows'][r[0]['row']]['loc'],r[0]['s'])]=(round(float(np.median(d)),2),len(r),round(float(np.median([u['gap'] for u in r]))))
    return out
P=load('IT');rng=np.random.default_rng(4);Q=broken(P)
A=off(P,Q);C=[]
for _ in range(5): C+=[v[0] for v in off(P,cuts(P,rng,[q['gap'] for q in Q if q['gap']<350])).values()]
a=np.array([v[0] for v in A.values()]);C=np.array(C)
print('runs of 3+ rows',len(a),'offset in rows: broken',np.percentile(a,[5,25,50,75,95]).round(2),'cut lines',np.percentile(C,[5,25,50,75,95]).round(2))
print('more than 0.35 of a row off: broken',np.mean(abs(a)>.35).round(3),'cut',np.mean(abs(C)>.35).round(3)); print('if starts were at random heights: 0.30')
print(sorted([(k,v) for k,v in A.items() if abs(v[0])>.3],key=lambda t:-abs(t[1][0])))
