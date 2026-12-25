"""Fit a direction-neutral comparison conditional on the real word lists on each page."""
from engine import *
from itertools import combinations
from scipy.special import expit
from moves import encode
import subprocess
MOD=dict(shuffle=[],word=[2],parts=[0,1],combined=[0,1,2])
def data(ws):
    groups0=defaultdict(list)
    for i,w in enumerate(ws):
        u=units(w.text);groups0[w.page,w.role,u[0],u[-1]].append(i)
    # Every proposed swap preserves both raw outer units, all roles and all page counts.
    cells=[v for v in groups0.values() if len(v)>=2]
    edges=[[] for w in ws]
    for i,w in enumerate(ws):
        for j in range(i+1,min(len(ws),i+6)):
            if ws[j].segment!=w.segment:break
            d=min(j-i,3)-1;edges[i].append([j,d]);edges[j].append([i,d])
    parts=[split(core(w.text)) for w in ws]
    a,b,c=[encode(v) for v in zip(*parts)]
    b=np.where([x[1]!='' for x in parts],b,-1)
    mat=np.stack([a,b,c],1)
    return cells,edges,mat
def comparisons(ws,cells,edges,mat):
    choices=[];weights=[]
    for cell in cells:
        for i,j in combinations(cell,2):
            if mat[i,2]==mat[j,2]:continue
            choices.append((i,j));weights.append(1/(len(cell)-1))
    left,right=np.array(choices).T
    nb=np.zeros((len(ws)+1,10),int)-1
    for i,row in enumerate(edges):
        for j,d in row:nb[i,5+(j-i)-(1 if j>i else 0)]=j
    x=np.zeros((len(left),9),int)
    for i,j in [(left,right),(right,left)]:
        for column in range(10):
            idx=nb[i,column];ok=(idx!=-1)&(idx!=j)
            d=min(2,4-column if column<5 else column-5)
            for a in range(3):
                v=mat[idx,a]
                x[:,3*a+d]+=ok*(v!=-1)*((mat[i,a]==v).astype(int)-(mat[j,a]==v))
    return left,right,np.array(weights),x
def estimate(x,w,k):
    if not k:return np.zeros(x.shape[1])
    col=[3*j+i for j in k for i in range(3)];m=x[:,col].astype(float)
    def fn(b):
        v=m@b
        return w@np.logaddexp(0,-v)+b@b*2,4*b-m.T@(w*expit(-v))
    r=minimize(fn,np.zeros(len(col)),jac=True,method='L-BFGS-B')
    assert r.success,r.message
    b=np.zeros(x.shape[1]);b[col]=r.x
    return b
def diagnose(ws):
    cells,edges,mat=data(ws)
    i,j,w,x=comparisons(ws,cells,edges,mat)
    f=np.array([t.half for t in ws])[i];hand=np.array([t.hand for t in ws])[i]
    print(len(cells),'cells',sum(map(len,cells)),'movable slots',len(w),'different-form swaps')
    params={k:[] for k in MOD}
    pred={}
    for name,k in MOD.items():
        score=np.zeros(len(w))
        for t in [0,1]:
            b=estimate(x[f!=t],w[f!=t],k);params[name].append(b.tolist())
            score[f==t]=x[f==t]@b
            if name in ('parts','combined'):print('test',t,name,'conditional weights',b.round(3))
        pred[name]=score
    def summary(keep,title):
        wt=w*keep
        sid=encode([ws[t].sheet for t in i]);m=sid.max()+1
        draw=np.random.default_rng(838).multinomial(m,[1/m]*m,size=4999)
        total=draw@np.bincount(sid,weights=wt)
        print(title,'n',keep.sum(),'weight',round(wt.sum(),1))
        stats={k:1-np.logaddexp(0,-v)/math.log(2) for k,v in pred.items()}
        for k in ['word','parts','combined','parts-word','combined-parts']:
            if '-' in k:
                a,b=k.split('-');u=stats[a]-stats[b]
            else:u=stats[k]
            z=wt*u*1000;ci=np.percentile((draw@np.bincount(sid,weights=z))/total,[2.5,97.5])
            m0=z.sum()/wt.sum()
            by=[round(float(z[hand==h].sum()/wt[hand==h].sum()),2) for h in HANDS]
            print(' %-15s %+6.2f [%+5.2f,%+5.2f]'%(k,m0,*ci),by)
    line=np.array([v.line for v in ws])
    summary(np.ones(len(w),bool),'all')
    summary(line[i]!=line[j],'cross row')
    if (line[i]==line[j]).sum()>0:summary(line[i]==line[j],'same row')
    return dict(cells=cells,edges=edges,tokens=mat.tolist(),params=params,fold=[a.half for a in ws])
def run():
    ws=corpus();model=diagnose(ws)
    (ROOT/'fixed.json').write_text(pack(model),encoding='ascii')
    for code,j in [('ZL',True),('IT',False),('RF',False)]:
        print(code,j);diagnose(corpus(code,j))
if __name__=='__main__':run()
