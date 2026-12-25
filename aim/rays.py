"""Do the two straight sections of q and a lower upright line up?
The fit uses two separated bands. It never samples the intervening scan rows.
"""
from geometry import *
def pixels():
    return np.memmap(work/'touch/review.rgb',mode='r',dtype='uint8',shape=(407,148,174,3))
def segment(z,u,v,s,up=False):
    # At most eight reference pixels from the anchor. Brightness weights in
    # a moving corridor. Positive slope means x increases down the photograph.
    points=[]
    for d in [2,3,4,5,6,7,8] if not up else [0,1,2,3,4,5,6,7,8]:
        y=int(round(v+s*d*(-1 if up else 1)))
        if not 1<=y<len(z)-1:continue
        initial=u+(.08 if up else -.04)*d*s
        prev=points[-1][1] if points else initial
        x0=.25*initial+.75*prev
        x=np.arange(max(0,int(round(x0-2.65*s))),min(174,int(round(x0+2.65*s))+1))
        val=np.maximum(0,z[y,x]-.24)
        w=val*np.exp(-.5*((x-x0)/(1.6*s))**2)
        if w.sum()<.35:continue
        points.append((y,float(x@w/w.sum()),float(np.max(val))))
    if len(points)<(7 if up else 6):return
    y,x,t=np.array(points).T
    a,c=np.polyfit((y-v)/s,(x-u)/s,1)
    rms=np.mean(((x-u)/s-c-a*(y-v)/s)**2)**.5
    if rms>.7 or abs(a)>.48 or abs(c)>2.2:return
    return a,c,rms
def measure():
    arr=pixels();out=[]
    for a in candidates():
        if not a['clean'] or a['kind']!='q' or a['gap']<22:continue
        s=a['scale']=float(a['scale']);z=tone(arr[int(a['case'])-1])
        u,v,x,y=[(a[k]+.5)*s-.5-float(a[j]) for k,j in [('ux','x0'),('uy','y0'),('bx','x0'),('by','y0')]]
        w=a['width']
        fits=[segment(z,u,v,s),segment(z,x-s*w*.5,y,s,True),segment(z,x+s*w*.5,y,s,True)]
        if not all(fits):continue
        q,l,r=fits
        if w+r[1]-l[1]-8*(r[0]-l[0])<3.5:continue
        row={k:a[k] for k in ['case','id','hand','sheet','page','letter','firm','zone','gap','width','dist','agree','pitch','visual']}
        for name,(slope,shift,rms) in zip('qlr',fits):
            row[name+'s']=number(slope);row[name+'x']=number(shift);row[name+'err']=number(rms)
        for k,d in [('half',a['gap']/2),('bar',16),('near',12)]:
            left,right=[a['dist']+q[1]+(a['gap']-d)*q[0]-(side*w*.5+post[1]-d*post[0]) for side,post in [(-1,l),(1,r)]]
            row[k+'L']=number(left);row[k+'R']=number(right)
        out.append(row)
    save('rays',out)
    return out
def howclose(a,b,test,d,sep=0):
    # Substitute a neighbor's lower slants (or upper slant) around the given anchor.
    swaplow=test in ['lower','both','placed']
    swapup=test in ['upper','both']
    l=b if swaplow else a;q=b if swapup else a
    x=a['dist']+q['qx']+(a['gap']-d)*q['qs']+sep
    points=[i*.5*a['width']+l[k+'x']-d*l[k+'s'] for i,k in [(-1,'l'),(1,'r')]]
    j=int(abs(x-points[0])>abs(x-points[1]))
    err=abs(x-points[j]);parallel=abs(q['qs']-l['lr'[j]+'s'])
    return np.array([min(err,6),err<=1,err<=2,err<=3,parallel<=.12,(err<=2 and parallel<=.12)])
def slope_checks(t):
    rows=[]
    for match in ['hand letter','hand','hand page','hand sheet letter']:
        for g in keys(t,match).values():
            if len(g)<2:continue
            for a in g:
                for level,d in [('half',a['gap']/2),('bar',16),('near',12)]:
                    real=howclose(a,a,'both',d)
                    for test in ['lower','upper','j2','j4']:
                        if test[0]=='j':
                            values=[howclose(a,a,'both',d,u*int(test[1])) for u in [-1,1]]
                        else:values=[howclose(a,b,test,d) for b in g if b!=a]
                        avg=np.mean(values,axis=0)
                        x=dict(match=match,level=level,test=test,**{k:a[k] for k in ['case','hand','sheet','firm','agree','letter']})
                        for m,y,z in zip('error one two three parallel both'.split(),real,avg):x[m]=number(y);x[m+'0']=number(z)
                        rows.append(x)
    save('slopes',rows)
if __name__=='__main__':
    t=measure()
    print(len(t),Counter(a['hand'] for a in t))
    slope_checks(t)
