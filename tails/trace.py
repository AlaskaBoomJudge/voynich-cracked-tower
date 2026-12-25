"""Trace descending ink one horizontal row at a time, stopping at breaks."""
from sample import *
import json
def rejects():
    out={}
    for line in (base/'review.txt').read_text().splitlines():
        if not line or line.startswith('#'):continue
        group,*ns=line.split()
        for n in ns:out[n]=group
    return out
def data():
    rows=get('windows')
    im=np.memmap(base/'samples.rgb','uint8','r',shape=(len(rows),146,110,3))
    decisions=rejects(); eight=cases()
    for a,img in zip(rows,im):
        a.update(reason=decisions.get(a['n'],''),valid=int(a['n'] not in decisions and a['group']!='check'))
        b=eight.get(a['id'])
        if b:a.update(dx=-float(b['dx']),dy=float(b['dy']))
        yield a,value(img)
def trace(z,cut=.30,end=34):
    # Coordinates relative to the lower right of the loop, positive left and down.
    path=[];cloud=[];x=60;last=0;vel=0
    for i in range(2,int(2*end)+1):
        y=36+i;dt=i-last
        if dt>4:break
        cols=np.flatnonzero(z[y,:]>=cut)
        if len(cols)==0:continue
        chunks=np.split(cols,np.flatnonzero(np.diff(cols)>1)+1)
        pred=x+vel*dt
        u=min(chunks,key=lambda cc:np.min(abs(cc-pred)))
        if np.min(abs(pred-u))>2+.80*dt:continue
        # Follow the strand that comes down from the right of the head.
        u=u[(u>=pred-9)&(u<=pred+6)]
        if not len(u):continue
        q=np.average(u,weights=z[y,u])
        if q>63+1.5*i or q<60-7-1.7*i:break
        if abs(q-pred)>3.5+dt:break
        vel=np.clip(.45*vel+.55*(q-x)/dt,-2.0,.5);x=q;last=i
        path.append([round((60-x)/2,3),i/2])
        cloud.extend([[(60-j)/2,i/2] for j in u])
    return np.array(path).reshape(-1,2),np.array(cloud).reshape(-1,2)
def paths(cut=.30):
    for a,z in data():
        if not a['valid']:continue
        p,m=trace(z,cut,a.get('dy',34))
        yield a,p,m
def preview():
    out={};stats=[]
    for a,p,m in paths():
        out[a['n']]=dict(path=p.tolist())
        if not len(p):print('missing',a['n']);continue
        stats.append(dict(n=a['n'],id=a['id'],hand=a['hand'],height=p[-1,1],left=max(p[:,0]),reach=max(m[:,0])))
    (base/'profiles.json').write_text(json.dumps(out))
    put('tipcheck',stats)
    for h,g in by(stats,'hand').items():
        print(h,len(g),np.quantile([a['height'] for a in g],[0,.25,.5,.75,1]),np.quantile([a['left'] for a in g],[0,.25,.5,.75,1]))
if __name__=='__main__':preview()
