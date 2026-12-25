"""Estimate line pitch from neighboring words and visually separate strips of the scan."""
from heads import image
from letters import *
from scipy.ndimage import gaussian_filter1d
def predict(xs,ys,ls):
    # Model nearby lines as parallel locally. No contribution from the target pair.
    a=np.array(xs);b=np.array(ys);l=np.array(ls)
    if not(len(l) and min(l)==0 and max(l)==1):return
    X=np.array([np.ones(len(l)),a,l]).T;w=1/(1+(a/1.85)**2)
    ridge=np.diag([0.,.55,0.])
    for _ in range(3):
        z=X.T*w
        u=np.linalg.solve(z@X+ridge,z@b)
        res=b-X@u
        w2=1/np.maximum(1.,abs(res)/6)
        w=w2/(1+(a/1.85)**2)
    high,slope,pitch=u
    return high,slope,pitch,float(np.median(abs(res)))
def read_ink(ink,x,s,high,slope,pitch,split=False):
    # Sum across narrow horizontal steps, avoiding the central writing entirely.
    # Retain only pairs of distinct neighboring ink peaks on the two predicted rows.
    gaps=[];rels=[];sides=[]
    for start in [-1.82,-1.38,-.94,.98,1.42,1.86]:
        off=start+.22
        xa,xb=round(x+start*s),round(x+(start+.44)*s)
        yhat=high+slope*off
        if xa<0 or xb>=ink.shape[1] or yhat<27 or yhat+pitch+27>=ink.shape[0]:continue
        yt=round(yhat)-25;yb=round(yhat+pitch)+25
        v=ink[yt:yb,xa:xb].mean(1)
        f=gaussian_filter1d(v,3.)
        peaks=(np.where((f[1:-1]>f[:-2])&(f[1:-1]>=f[2:]))[0]+1)
        select=[]
        for y in [yhat,yhat+pitch]:
            z=peaks[(abs(peaks+yt-y)<min(15,.43*pitch))&(f[peaks]>2)]
            if not len(z):break
            a=z[np.argmax(f[z]*np.exp(-.5*((z+yt-y)/10.)**2))]
            select.append((a,f[a]))
        if len(select)!=2:continue
        span=select[1][0]-select[0][0]
        if not (18<=span<=75 and abs(span-pitch)<17):continue
        gaps.append(span);rels.append(min(u[1] for u in select));sides.append(off>0)
    # Require support on at least two strips.
    if split:
        def med(t):return float(np.median(t)) if len(t)>=2 else ''
        return (med(gaps),med([g for g,b in zip(gaps,sides) if not b]),med([g for g,b in zip(gaps,sides) if b]))
    if len(gaps)<2:return ('',len(gaps),0,'','')
    g=np.median(gaps)
    return (round(float(g),2),len(gaps),int(len(set(sides))==2),round(float(np.median(abs(np.array(gaps)-g))),2),round(float(np.median(rels)),2))
def measurements():
    boxes=defaultdict(list);reg=mapped()
    words={r['id']:r for r in read('words.csv')}
    for b in read('boxes.csv'):
        boxes[b['page'],int(b['line'])].append((b['id'],.5*(float(b['left'])+float(b['right'])),float(b['center'])))
    cases=list(edge_data())
    out=[];p=''
    for r in cases:
        if r['page'] not in reg:continue
        if r['page']!=p:
            p=r['page'];ink=image(p)
        line=int(r['id'].split('.')[1]);j=int(r['id'].split('.')[2])
        w=words[tag(p,line,j-1)];s=float(w['s'])*reg[p]['sx'];x=float(w['x2'])*reg[p]['sx']+reg[p]['x0']+.28*s
        xs=[];ys=[];ls=[]
        for rel in [0,1]:
            for i,dx,cy in boxes[p,line-1+rel]:
                d=(dx-x)/s
                if abs(d)>3.5 or i in (r['id'],r['upper']):continue
                xs.append(d);ys.append(cy);ls.append(rel)
        fitp=predict(xs,ys,ls)
        if not fitp:continue
        high,slope,pitch,error=fitp
        if not (18<=pitch<=80 and error<=9 and abs(slope)<.27*s and len(xs)>=4):continue
        gap,n,both,dev,rel=read_ink(ink,x,s,high,slope,pitch)
        out.append(dict(**r,x=round(x,2),width=round(s,2),high=round(high,2),slope=round(slope,3),pitch=round(pitch,2),
                        residual=round(error,2),used=len(xs),gap=gap,strips=n,both=both,mad=dev,contrast=rel))
    write('spacing.csv',out)
    z=[a for a in out if a['gap']!='']
    print(len(out),len(z),sum(r['both'] for r in z),np.quantile([a['gap'] for a in z],[.1,.25,.5,.75,.9]),flush=True)
if __name__=='__main__':measurements()
