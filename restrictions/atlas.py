"""Counts and conditional opportunities for textual adjacencies and two consecutive edits."""
from pathlib import Path
import sys,math,csv
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'persistence'))
from engine import stream,core,units,split,groups,edit,small,codeof,HANDS,np,Counter,defaultdict,lru_cache
from moves import encode
from scipy.special import xlogy
from itertools import product
def form(x):return core(x)
@lru_cache(None)
def features(x):
    c=core(x);a=units(x);b=units(c)
    return {'start':a[0],'end':a[-1],'head':b[0],'last':b[-1],
        'front2':''.join(b[:2]),'tail2':''.join(b[-2:]),'rest':''.join(b[1:]) or '_',
        'core':c,'raw':x,'left2':''.join(a[:2]),'right2':''.join(a[-2:]),
        'width':str(min(7,len(b))),'intro':a[0] if len(a)==1 else a[0]+'+','outro':a[-1] if len(a)==1 else '+'+a[-1]}
@lru_cache(None)
def clipped(x,y):
    a,b=units(x),units(y)
    e=edit(x,y)
    side=e.side
    typ='same' if side=='=' else 'all' if side=='X' else ('small' if small(e) else 'big')+side
    n=len(b)-len(a)
    count=side if side in ('=','X') else side+(' drop' if not e.new else ' add' if not e.old else ' change')
    return (side,typ,count,'longer' if n>0 else 'shorter' if n<0 else 'equal',str(max(-2,min(2,n))))
def reduce(xs,k):
    x=[features(t)[k] for t in xs];cnt=Counter(x)
    return x
def key(t,h):return features(t)[h]
def sets(ws):
    e=np.array([i for i in range(len(ws)-1) if ws[i+1].before=='plain'])
    t=e[[i>0 and ws[i].before=='plain' for i in e]]
    return e,t
def groupkey(ws,idx,mode):
    if mode=='page':return [(ws[i].page,ws[i+1].role) for i in idx]
    if mode=='both':return [(ws[i].page,ws[i].role,ws[i+1].role) for i in idx]
    if mode=='contact':return [(ws[i].page,ws[i+1].role,units(ws[i].text)[-1],units(ws[i+1].text)[0]) for i in idx]
    if mode=='middle':return [(ws[i].page,ws[i].text) for i in idx]
    if mode=='corecenter':return [(ws[i].page,core(ws[i].text)) for i in idx]
    if mode=='centrole':return [(ws[i].page,ws[i].text,ws[i].role) for i in idx]
    if mode=='handmid':return [(ws[i].hand,ws[i].text) for i in idx]
    raise KeyError(mode)
def moments(g,x,y,nx,ny):
    count=np.bincount(g)
    n=len(count)
    left=np.bincount(g*nx+x,minlength=n*nx).reshape(n,nx)
    right=np.bincount(g*ny+y,minlength=n*ny).reshape(n,ny)
    obs=np.bincount(x*ny+y,minlength=nx*ny).reshape(nx,ny)
    p=left/count[:,None];q=right/count[:,None]
    ex=left.T@q
    v=(left*(1-p)).T@(right*(1-q)/np.maximum(count[:,None]-1,1))
    return obs,ex,v
def cats(s,limit):
    freq=Counter(s);v=[k for k,n in freq.most_common(limit)]
    ids={k:i for i,k in enumerate(v)}
    return np.array([ids.get(k,len(v)) for k in s]),v
def paired(ws,mode,panels):
    idx=sets(ws)[0];g=encode(groupkey(ws,idx,mode))
    xs=[w.text for w in ws];z={}
    for k in set(sum([list(x) for x in panels],[])):
        z[k]=cats(reduce(xs,k),90)
    for lhs,rhs in panels:
        a,ca=z[lhs];b,cb=z[rhs]
        o,e,v=moments(g,a[idx],b[idx+1],len(ca)+1,len(cb)+1)
        yield from inspect(lhs+'>'+rhs,ca,cb,o,e,v)
def inspect(label,ca,cb,o,e,v):
    for i,j in zip(*np.where((e>=3.0)&(v>.05))):
        if i>=len(ca) or j>=len(cb):continue
        dev=math.sqrt(max(0,2*(xlogy(o[i,j],o[i,j]/e[i,j])-o[i,j]+e[i,j])))
        yield (label,ca[i],cb[j],int(o[i,j]),round(float(e[i,j]),3),round(float(v[i,j])**.5,3),
            round(float((o[i,j]-e[i,j])/v[i,j]**.5),3),round(float(np.sign(o[i,j]-e[i,j])*dev),3))
def changes(ws,mode):
    idx=sets(ws)[1];g=encode(groupkey(ws,idx,mode))
    for desc,fn in [('literal',str),('reduced',core)]:
        x=[fn(w.text) for w in ws]
        m=[clipped(x[i],x[i+1]) if ws[i+1].before=='plain' else ('-',)*5 for i in range(len(ws)-1)]
        for j,k in enumerate(('side','kind','action','size','delta')):
            a,ca=cats([v[j] for v in m],60)
            o,e,v=moments(g,a[idx-1],a[idx],len(ca)+1,len(ca)+1)
            yield from inspect(desc+'_'+k,ca,ca,o,e,v)
def show(z):
    z=sorted(z,key=lambda t:t[-1])
    print('strongest deficits',*z[:9],sep='\n')
    print('largest zeroes',*sorted([v for v in z if v[3]==0],key=lambda t:-t[4])[:6],sep='\n')
    print('excess',*z[-3:],sep='\n')
panels=[('end','start'),('start','start'),('end','end'),('head','head'),('last','head'),('last','last'),('head','last'),('tail2','head'),('last','front2'),('rest','rest'),('core','core'),('raw','raw'),('width','width'),('outro','intro'),('right2','left2'),('end','left2'),('right2','start'),('end','head'),('last','start'),('start','end'),('front2','front2'),('tail2','tail2')]
if __name__=='__main__':
    ws=stream()
    with (base/'scan.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow('control panel left right actual expected sd z signed_deviance'.split())
        for mode in ['page','contact','middle','centrole','handmid']:
            z=list(paired(ws,mode,panels) if mode in ('page','contact') else changes(ws,mode))
            print(mode,len(z))
            show(z)
            for item in sorted(z,key=lambda row:row[-1]):wr.writerow((mode,*item))
